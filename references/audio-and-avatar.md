# Audio, portrait, and avatar playbook

## Two-stage narration

Separate two goals that speech systems often conflate:

1. **Performance** — native pronunciation, rhythm, pacing, and emotion.
2. **Identity** — the authorized personal timbre.

Generate the native performance first, then apply the personal timbre in
Jianying/CapCut with **换音色**.

This is the preferred foreign-language workflow because a direct clone may
preserve vocal identity while retaining non-native phrasing.

## Voice-direction template

```text
Language/locale:
Role: contemporary YouTube technology creator
Energy: bright, confident, expressive
Texture: warm, smooth, full-bodied; never shrill
Pacing: retention-focused but conversational
Delivery: crisp consonants, natural contractions, varied sentence lengths
Recording: clean, dry, close microphone
Avoid: corporate announcer tone, shouting, breathy whisper, distortion,
background noise, music, reverb, overacting, imitation of a real creator
```

English starting direction:

```text
Natural contemporary General American pronunciation with an easy West Coast
feel. Young adult woman, sunny and self-assured. Energetic like a strong
YouTube host, but warm and conversational rather than loud or sharp.
```

## Audio preview

Use 10–15 seconds containing:

- the hook
- one fast sentence
- product names or acronyms
- open vowels
- sibilants and plosives
- one emotionally emphasized phrase

Judge native fluency and performance before judging similarity to the user's
personal voice.

## Jianying/CapCut timbre replacement

1. Import the pronunciation master.
2. Select the audio clip.
3. Open the right-side audio controls.
4. Choose **换音色**.
5. Apply the user's authorized saved voice.
6. Export the transformed audio.
7. Compare it against the pronunciation master.

Reject the transformed audio if it introduces:

- smeared consonants
- missing word endings
- metallic or phasey artifacts
- pumping noise
- clipped breaths or beginnings
- unstable pitch
- loss of native rhythm

Preserve the pronunciation master so timbre conversion can be retried without a
new TTS generation.

## Portrait acceptance

- Square aspect ratio, preferably 1024 × 1024 or larger.
- Sharp lip edges and unobstructed mouth.
- Head, shoulders, and upper torso visible.
- Direct or near-direct eye contact.
- Relaxed asymmetry rather than rigid centered posture.
- Natural home/studio setting with believable depth.
- Skin tone responds to room light; shadows agree with visible sources.
- No waxy beauty-filter skin or enlarged eyes.
- No strong frozen hand gesture near the face.
- No hair or clothing edge crossing the lips.

## HeyGen preview

Review at normal speed and around strong consonants:

- lips do not open wider than speech requires
- jaw does not lengthen or narrow the face
- teeth do not flicker
- lip corners remain attached
- cheeks and nose remain stable
- blinking feels plausible
- head movement is restrained
- shoulders do not rubber-band
- background remains fixed
- audio begins and ends cleanly

If mouth amplitude is too large, try:

1. lower avatar motion or expressiveness
2. use a cleaner neutral portrait
3. use more naturally paced audio
4. try another provider mode

## Body-motion decision

Small picture-in-picture presenters do not need large hand gestures, but a wide
view of a completely frozen torso looks synthetic.

Choose one:

- **Good face + weak arms:** crop to head, shoulders, and upper chest.
- **The story needs gesture:** regenerate with a restrained motion prompt and
  verify hands, elbows, and shoulders in the preview.
- **Gesture artifacts appear:** return to a tighter talking-head crop.

Do not add random whole-card wobble to simulate body motion.

## Audio-to-avatar rules

- Use the final approved clean narration.
- Remove long leading silence without cutting the first phoneme.
- Preserve a short natural tail after the last word.
- Keep avatar audio free of background music.
- Add music only in final post-production when the product story benefits.
- Verify full avatar duration against narration before HyperFrames assembly.
