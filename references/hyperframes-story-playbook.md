# HyperFrames product-story playbook

## Story principle

The 16:9 surface is not a decorative background behind the speaker. It is the
main explanation. The presenter supplies continuity; the product story supplies
proof and comprehension.

## Evidence hierarchy

Prefer, in order:

1. real product UI and real interaction
2. clean reconstruction informed by current UI
3. designed narrative card
4. explicitly labeled concept demo

Use screenshots when proof matters. Use designed cards when an idea is easier to
understand than a dense interface. Do not stretch one screenshot across every
sentence.

## Proven visual rhythm

```text
brand opening
-> product hook
-> designed problem card
-> real proof
-> designed mechanism
-> real intervention flow
-> hero collaboration concept/proof
-> designed reframe
-> in-product CTA
-> silent action close
```

This alternation keeps the film visually rich while remaining credible.

## Storyboard record

For every scene record:

- narration line
- exact start and duration
- scene purpose
- documentary/reconstruction/concept status
- visual description
- real asset candidates
- transition intent
- approval status

Keep one narration idea per scene unless two short ideas form one inseparable
proof beat.

## Timing

- Probe the final narration duration.
- Transcribe with word timestamps.
- Correct words against the approved script without replacing measured timing.
- Derive scene durations from narration boundaries.
- Add explicit silent opening and closing durations.
- Make the master duration equal:

```text
opening + narration + closing
```

- The presenter and captions begin at narration start and end before the silent
  closing.

## Branded opening

- Use transparent official marks.
- Make partners equal in **visual weight**, not merely equal CSS width.
- Use one naming lockup below the marks.
- Avoid repeating names directly under each mark when the lockup already names
  both.
- No presenter or captions.
- 1.2–2.0 seconds is usually enough.

## Silent closing

End on the real next action:

- search in a plugin market
- click install
- join a workspace
- open a project
- scan a QR code
- visit a URL

Hold 2–3 seconds so the action is readable. Remove presenter and captions.

## Product UI reconstruction

When clean capture is unavailable:

- match the real navigation hierarchy
- preserve relative panel widths and chrome density
- use current labels and controls
- simplify only at the level needed for video readability
- never invent released behavior

If showing future multi-agent cursors, label the scene `CONCEPT DEMO` and use
distinct names/colors so the idea is legible.

## Designed narrative cards

Use:

- one editorial statement
- one short supporting sentence
- unequal card dimensions
- intentional offsets and whitespace
- restrained typography and color

Avoid repeated equal-width card grids and generic dashboard ornament.

## Animation

- Use seek-safe paused timelines.
- Prefer transforms and opacity.
- Animate the action being explained: cursor selection, comment anchoring,
  version change, install press, or connection reveal.
- Do not add motion everywhere merely to avoid stillness.
- Use short overlapping transitions only when they preserve continuity.
- Keep a common environmental floor behind all scenes.

## HyperFrames build sequence

1. Create `BRIEF.md`.
2. Create and approve `STORYBOARD.md`.
3. Build each frame as a sub-composition.
4. Assemble exact start/duration metadata.
5. Add narration, presenter, and captions on separate tracks.
6. Add seek-safe transitions.
7. Run `hyperframes check`.
8. Capture a midpoint for every scene.
9. Generate the animation map and verify no unexplained dead zones.
10. Open the final Studio timeline.
11. Render only after user approval.

## Review questions

- Does the hook show the new relationship immediately?
- Does every factual claim have visual evidence?
- Are concept states labeled?
- Does the product remain legible behind the presenter?
- Are there enough designed breaks from product screenshots?
- Does each scene change because the narration changes, not because a template
  demands another card?
