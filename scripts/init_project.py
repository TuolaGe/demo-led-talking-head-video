#!/usr/bin/env python3
"""Initialize a 16:9 demo-led talking-head production project."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path


DIRECTORIES = (
    "inputs/brand",
    "scripts",
    "audio",
    "presenter",
    "hyperframes/assets",
    "hyperframes/compositions",
    "hyperframes/snapshots",
    "work",
    "outputs",
)


def write_if_missing(path: Path, text: str) -> None:
    if not path.exists():
        path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True)
    parser.add_argument("--project", required=True)
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    for directory in DIRECTORIES:
        (root / directory).mkdir(parents=True, exist_ok=True)

    write_if_missing(
        root / "inputs" / "authorization.md",
        "# Authorization\n\n"
        "- portrait: pending\n"
        "- voice: pending\n"
        "- script: pending\n"
        "- brand/product media: pending\n"
        "- publishing purpose: pending\n",
    )
    write_if_missing(
        root / "inputs" / "brief.md",
        "# Brief\n\n"
        "- product:\n"
        "- audience:\n"
        "- verified claim/status:\n"
        "- target language:\n"
        "- desired duration: 35–50 seconds\n"
        "- CTA:\n",
    )
    write_if_missing(
        root / "inputs" / "product-sources.md",
        "# Product sources\n\n"
        "List official URLs, screenshots, recordings, and claim evidence.\n",
    )

    for lang in ("zh", "en", "ja", "es"):
        write_if_missing(
            root / "scripts" / f"script-{lang}.md",
            f"# Script — {lang}\n\n"
            "## Spoken script\n\n"
            "Pending.\n\n"
            "## Estimated duration\n\n"
            "Pending.\n\n"
            "## Pronunciation notes\n\n"
            "Pending.\n\n"
            "## Claim/status notes\n\n"
            "Pending.\n\n"
            "## Suggested visual proof\n\n"
            "Pending.\n",
        )

    state_path = root / "work" / "job-state.json"
    if not state_path.exists():
        state = {
            "project": args.project,
            "created_at": date.today().isoformat(),
            "format": {
                "aspect_ratio": "16:9",
                "type": "product-demo-plus-presenter",
                "canvas": [1920, 1080],
                "presenter_shape": "rounded-square",
            },
            "authorization": {
                "portrait": False,
                "voice": False,
                "script": False,
                "brand_product_media": False,
                "publishing": False,
            },
            "scripts": {
                "zh": "scripts/script-zh.md",
                "en": "scripts/script-en.md",
                "ja": "scripts/script-ja.md",
                "es": "scripts/script-es.md",
                "production_language": None,
                "approved": False,
            },
            "audio": {
                "pronunciation_master": None,
                "personal_voice": None,
                "transcript": None,
                "audio_meta": None,
                "approved": False,
            },
            "presenter": {
                "portrait": "inputs/portrait-square.png",
                "preview_video_id": None,
                "preview_path": "presenter/preview-15s.mp4",
                "preview_approved": False,
                "full_video_id": None,
                "raw_path": "presenter/full-square-raw.mp4",
                "crop": None,
            },
            "hyperframes": {
                "brief": "hyperframes/BRIEF.md",
                "storyboard": "hyperframes/STORYBOARD.md",
                "storyboard_approved": False,
                "studio_preview_approved": False,
                "duration_seconds": None,
            },
            "output": {
                "path": None,
                "validated": False,
            },
        }
        state_path.write_text(
            json.dumps(state, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    print(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
