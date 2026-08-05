# Demo-led Talking-head Video Skill

This folder is a portable skill for producing a polished 16:9 product-demo video with a square or circular talking-head presenter, multilingual scripts, authorized voice workflow, HyperFrames visuals, branded opening/closing, and word-synchronized captions.

## Install

### Codex

Copy this whole folder to:

```text
~/.codex/skills/demo-led-talking-head-video
```

Then restart Codex and invoke:

```text
$demo-led-talking-head-video
```

### Claude Code

Copy this whole folder to:

```text
~/.claude/skills/demo-led-talking-head-video
```

Then start a new Claude Code session and ask it to use `demo-led-talking-head-video`.

## Start a production

```bash
python3 scripts/init_project.py \
  --root /absolute/path/to/new-project \
  --project new-project
```

The command creates the approval record, four language scripts, media folders, and delivery folders expected by the workflow.

## Validate a final export

```bash
python3 scripts/validate_delivery.py \
  --video /absolute/path/to/final.mp4 \
  --expected-duration 48.303 \
  --presenter-crop 340:340:1528:684
```

The validator checks the 16:9 canvas, audio stream, duration, and whether the presenter region contains actual frame-to-frame motion.

## Included precedent

`examples/open-design-codex-team-16x9/` records the accepted Open Design × Codex production as a sanitized precedent. It contains decisions and measured settings, not private credentials or licensed source media.
