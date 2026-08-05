# Compositing and captions

## Presenter geometry

The presenter supports the product. On 1920 × 1080:

- default square size: 320–380 px
- right margin: 44–64 px
- bottom margin: 48–72 px
- corner radius: 20–28 px
- thin white border and soft lavender/neutral shadow

Use a circle when the presenter should be lighter. A circular mask needs extra
face-safe padding and should not clip hair or chin.

## Tight crop for static torso

If the raw square video shows good facial motion but frozen arms, place it
inside an overflow-hidden wrapper and zoom the inner video around the face.

Starting values:

```css
.presenter-shell {
  position: absolute;
  width: 340px;
  height: 340px;
  overflow: hidden;
  border-radius: 24px;
}
.presenter {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 50% 24%;
  transform: scale(1.34);
  transform-origin: 50% 30%;
}
```

Animate the shell for entrance/exit, not the already scaled inner video.

## Presenter timing

- No presenter during the silent brand opening.
- Enter over 0.35–0.55 seconds at narration start.
- Remain continuous across narrated scenes.
- Exit before the silent closing.
- Keep audio owned by the narration track; mute the presenter video in the
  composition to avoid double audio.

## Caption timing

Transcribe the final narration into:

```json
{
  "text": "spoken word",
  "start": 12.34,
  "end": 12.61
}
```

Correct recognition errors against the approved script while preserving each
word's measured start/end.

Group words by spoken phrase, not by a fixed word count. Keep groups short
enough to read in one glance.

## Caption states

Use three visual states:

1. upcoming — slightly muted white
2. active — high-contrast accent pill
3. spoken — full white

Use `gsap.set` to apply classes at word times so state remains correct during
random seeks and frame-by-frame rendering. Avoid timeline callbacks.

## Caption layout

Starting point for 1920 × 1080:

```text
stage left: 70 px
stage right: presenter width + 150–190 px
stage top: about 900 px
stage height: about 180 px
maximum lines: 2
font: Inter or brand sans
font size: 34–46 px
font weight: 700–800
line height: about 1.18
```

Caption strip:

- near-black background at 80–88% opacity
- compact padding
- 8–12 px radius
- subtle shadow
- active accent chosen for high contrast

Do not put captions beneath the presenter. Do not cover an important product
button or label.

## Proven active-word style

- white phrase text
- lime active-word pill
- dark active-word text
- 0.98 → 1.00 scale hit over roughly 0.16 seconds
- no large bounce, spin, or vertical jump

The active word should make audio tracking obvious without distracting from the
product.

## Brand and logo handling

- Use official transparent PNG/SVG assets.
- Inspect alpha; do not place a black-background logo on a light card.
- Compare visual weight by mark area, not raw file dimensions.
- Align partner marks by their visible optical centers, not only by identical
  image boxes or `align-items:center`. Transparent padding and bottom-heavy
  geometry can make mathematically centered logos look vertically misaligned.
- Capture a settled opening frame, compare the visible top/bottom bounds, and
  apply a small per-mark optical offset when needed.
- Keep one consistent Open Design/partner lockup.
- Distinguish official logos from reconstructed UI icons.

Decorative geometry in a brand opening should reinforce a real brand motif.
Remove generic thin rings, orbits, and framing circles when they compete with
the marks or look like an accidental selection outline.

## Layer order

A typical master timeline:

```text
scene tracks: 0 / 1
presenter video: 3
captions: 4
narration audio: 10
```

The exact indices may change, but the semantic separation should remain.

## Final composition checks

- presenter and captions share narration start/end
- opening and closing remain clean
- presenter does not pop at scene boundaries
- caption group changes do not flash
- active word matches speech
- the presenter crop shows face, hair, chin, and shoulders comfortably
- the product remains the main visual
