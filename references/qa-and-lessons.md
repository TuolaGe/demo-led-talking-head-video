# QA and lessons from the validated production

## What improved the result

- Replacing direct foreign-language cloning with a native pronunciation master
  followed by Jianying/CapCut timbre replacement.
- Shortening the English script until it sounded like a YouTube creator rather
  than an advertisement.
- Alternating real product proof with designed narrative cards.
- Reconstructing Codex UI coherently instead of scattering disconnected
  screenshots.
- Using real Open Design screenshots for proof and labeling multi-agent behavior
  as a concept demo.
- Adding a silent brand opening and a concrete Plugin Market closing.
- Correcting partner marks by rendered optical alignment instead of trusting
  equal CSS dimensions.
- Using word-level captions with one active highlighted word.
- Reducing the presenter from 410 px to 340 px on a 1080p canvas.
- Cropping the presenter to head and shoulders when the raw avatar's arms were
  visibly static.

## Problems to catch early

### Script

- translated English
- long feature lists
- filler requiring theatrical acting
- false launch status
- repeated CTA

### Audio

- environmental noise or reverb
- shrill “high energy”
- direct clone with non-native rhythm
- clipped first phoneme
- excessive speed that strains lip sync

### Portrait/avatar

- formal passport posture
- waxy generated skin
- long face or enlarged eyes
- wide mouth amplitude
- frozen torso in a large picture-in-picture
- unstable teeth or jaw

### Storyboard

- every scene is a full screenshot
- product UI does not resemble the real product
- cards are equal, rigid, and template-like
- speculative behavior is presented as released
- CTA does not show a real next action

### Composition

- presenter covers a control
- captions occupy the same region as the presenter
- logos have accidental opaque backgrounds
- partner logos are technically equal-sized but visually unbalanced
- transparent padding or asymmetric geometry shifts a logo's optical center
- generic thin circles make the opening look accidental or template-like
- narration duration is rounded instead of probed
- captions are evenly timed rather than word-timed
- opening/closing contain stray presenter frames
- transition creates a black frame

## Sparse-keyframe warning

An avatar source may have long keyframe intervals. HyperFrames can pre-extract
frames, but verify the final render rather than trusting the preview.

Check movement in the presenter crop across adjacent frames. If it freezes,
re-encode the source before rerendering:

```bash
ffmpeg -i input.mp4 \
  -c:v libx264 -r 30 -g 30 -keyint_min 30 \
  -movflags +faststart -c:a copy output-keyframes.mp4
```

## Final file QA

- file exists and is non-empty
- 16:9 dimensions, preferably 1920 × 1080
- H.264 video and AAC audio
- 30 fps unless deliberately different
- duration matches the declared composition within 0.1 seconds
- audio stream is present and complete
- first and last intended words are intact
- no frozen presenter segment
- no black or blank transition frame
- all ten or expected scene beats appear
- captions remain inside safe area
- active word advances throughout narration
- no presenter/caption in silent intro/outro

Generate a final contact sheet from the rendered MP4 and inspect opening,
problem, proof, mechanism, team hero, reframe, and closing frames.

For the opening, inspect a settled frame at full resolution. Measure what the
eye sees: the visible mark bounds and optical mass, not the outer PNG/SVG box.

## Distribution

Ship:

- `SKILL.md`
- `agents/`
- `references/`
- `scripts/`
- `evals/`
- sanitized examples

Do not ship:

- API keys or `.env`
- personal portrait or voice sample
- raw or final avatar containing the user's likeness
- private product screenshots without permission
- signed URLs
- local job-state records containing private IDs
