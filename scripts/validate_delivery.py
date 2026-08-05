#!/usr/bin/env python3
"""Validate a delivered 16:9 demo-led talking-head MP4 with ffprobe."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def probe(path: Path) -> dict[str, Any]:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise SystemExit("ffprobe is required")
    result = run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration,size,format_name",
            "-show_entries",
            "stream=codec_type,codec_name,width,height,r_frame_rate",
            "-of",
            "json",
            str(path),
        ]
    )
    if result.returncode:
        raise SystemExit(result.stderr.strip() or f"ffprobe failed for {path}")
    return json.loads(result.stdout)


def duration(data: dict[str, Any]) -> float:
    return float(data.get("format", {}).get("duration", 0))


def presenter_motion_hashes(
    path: Path,
    crop: str,
    start: float,
    sample_duration: float,
) -> int:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise SystemExit("ffmpeg is required for presenter motion validation")
    result = run(
        [
            ffmpeg,
            "-v",
            "error",
            "-ss",
            str(start),
            "-t",
            str(sample_duration),
            "-i",
            str(path),
            "-vf",
            f"crop={crop},fps=10",
            "-f",
            "framemd5",
            "-",
        ]
    )
    if result.returncode:
        raise SystemExit(result.stderr.strip() or "presenter motion check failed")
    hashes = {
        line.rsplit(",", 1)[-1].strip()
        for line in result.stdout.splitlines()
        if line and not line.startswith("#") and "," in line
    }
    return len(hashes)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--video", required=True)
    parser.add_argument("--expected-duration", type=float)
    parser.add_argument("--duration-tolerance", type=float, default=0.1)
    parser.add_argument("--min-width", type=int, default=1920)
    parser.add_argument("--min-height", type=int, default=1080)
    parser.add_argument(
        "--presenter-crop",
        help="Optional ffmpeg crop expression w:h:x:y, e.g. 340:340:1528:684",
    )
    parser.add_argument("--motion-start", type=float, default=10.0)
    parser.add_argument("--motion-duration", type=float, default=2.0)
    parser.add_argument("--min-unique-presenter-frames", type=int, default=3)
    args = parser.parse_args()

    video_path = Path(args.video).expanduser().resolve()
    if not video_path.is_file():
        raise SystemExit(f"video does not exist: {video_path}")

    data = probe(video_path)
    issues: list[str] = []
    video_streams = [
        stream for stream in data.get("streams", [])
        if stream.get("codec_type") == "video"
    ]
    audio_streams = [
        stream for stream in data.get("streams", [])
        if stream.get("codec_type") == "audio"
    ]

    width = height = 0
    if not video_streams:
        issues.append("no video stream")
    else:
        width = int(video_streams[0].get("width", 0))
        height = int(video_streams[0].get("height", 0))
        if width <= height:
            issues.append(f"video is not landscape: {width}x{height}")
        if width < args.min_width or height < args.min_height:
            issues.append(
                f"resolution below {args.min_width}x{args.min_height}: "
                f"{width}x{height}"
            )
        ratio_error = abs((width / height) - (16 / 9)) if height else 1
        if ratio_error > 0.015:
            issues.append(f"aspect ratio is not close to 16:9: {width}x{height}")

    if not audio_streams:
        issues.append("no audio stream")

    actual_duration = duration(data)
    report: dict[str, Any] = {
        "ok": False,
        "video": str(video_path),
        "resolution": [width, height],
        "duration_seconds": actual_duration,
        "issues": issues,
    }

    if args.expected_duration is not None:
        delta = abs(actual_duration - args.expected_duration)
        report["expected_duration_seconds"] = args.expected_duration
        report["duration_delta_seconds"] = delta
        if delta > args.duration_tolerance:
            issues.append(
                f"duration delta {delta:.3f}s exceeds "
                f"{args.duration_tolerance:.3f}s"
            )

    if args.presenter_crop:
        unique = presenter_motion_hashes(
            video_path,
            args.presenter_crop,
            args.motion_start,
            args.motion_duration,
        )
        report["unique_presenter_frames"] = unique
        if unique < args.min_unique_presenter_frames:
            issues.append(
                "presenter crop appears frozen: "
                f"{unique} unique sampled frames"
            )

    report["ok"] = not issues
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
