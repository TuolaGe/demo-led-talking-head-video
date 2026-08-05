# Accepted caption style

## Layout

- Position: lower-left safe area
- Maximum: two lines
- Avoid: presenter card, primary controls, product labels, and CTA
- Grouping: short spoken phrases, not full grammatical sentences
- Case: preserve natural English capitalization

## Word behavior

- Completed and upcoming words remain white.
- The currently spoken word receives a high-contrast lime pill and a restrained scale emphasis.
- Timing is driven by word timestamps from the approved narration, not estimated evenly from the sentence length.
- Rendering must be seek-safe: set the complete visual state from the current time on every update.

## Accepted implementation pattern

Use one caption group for the current phrase and one span per word. On every HyperFrames update:

1. Determine the active phrase from absolute composition time.
2. Determine the active word from its start and end timestamps.
3. Reset every word to its deterministic base state.
4. Apply the active pill and scale using `gsap.set`.

Do not rely on a fire-once timeline for captions; seeking, capture, and export must produce the same frame.

