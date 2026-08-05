# Four-language creator script playbook

## Why the accepted pattern worked

The reference script sounded like a creator sharing a useful change rather than
a company reading a launch announcement. It made the product visible through
verbs—watch, connect, comment, edit, share—and saved the largest implication for
the second half.

Reuse the reasoning and arc, not product-specific claims.

## Narrative arc

1. **Identity-changing hook**  
   State the consequence in one vivid line.  
   Pattern: “Your [familiar tool] just got [a surprising capability or
   teammate].”

2. **Shared old routine**  
   Name a frustration the audience recognizes. Use direct second-person
   language and no setup paragraph.

3. **Plain-language change**  
   Introduce the product with a simple verb: changes, opens, connects, shows,
   or lets.

4. **Visible proof**  
   Describe what the viewer can now see happening. This line should map cleanly
   to a real product scene.

5. **Mechanism**  
   Name only the systems necessary to make the claim credible.

6. **Audience participation**  
   Show how a person can intervene: comment, edit, redirect, approve, compare,
   or share.

7. **Escalation**  
   Reveal the larger workflow or team implication after the first proof has
   earned attention.

8. **Conversational reframe**  
   Summarize the implication in spoken language—“So yeah…”, “换句话说…”, or a
   natural equivalent—instead of a slogan stack.

9. **Low-friction CTA**  
   Tell viewers where to find it or what to try. Do not manufacture urgency.

## Tone

- Creator-led, curious, bright, and confident.
- Excited because the behavior is useful, not because every line is shouted.
- Concrete and visual.
- Short hook, varied pacing, one thought per breath group.
- Warm enough to feel human; precise enough to support product proof.
- Avoid “No, seriously” and similar filler unless the approved performance
  genuinely earns it.
- Avoid long feature lists, stacked adjectives, press-release syntax, and
  repeated exclamation marks.
- Do not promise launch status the source does not support.

## Length defaults

These are starting ranges, not quotas:

| Language | Typical 35–50 second range | Notes |
|---|---:|---|
| English | 95–135 words | General American creator pace |
| Chinese | 180–260 Chinese characters | Avoid dense written clauses |
| Japanese | 220–320 Japanese characters | Natural spoken connectors |
| Spanish | 100–145 words | Neutral international Spanish by default |

Read every version aloud. A shorter complete script is better than a padded one.

## Localization

### Chinese

- Prefer colloquial verbs and clean pauses.
- Break long noun stacks into two spoken sentences.
- Preserve English product names when that is the accepted brand form.
- Translate the implication, not every English discourse marker.

### English

- Use contractions and direct second-person language.
- Prefer native collocations such as “jump in,” “check it out,” “keeps going,”
  and “shared workspace” when they fit.
- A West Coast creator feel comes from ease, warmth, pacing, and confidence—not
  slang overload.
- Remove wording that sounds translated from Chinese.

### Japanese

- Use polite but contemporary creator speech unless another register is
  requested.
- Rebuild natural Japanese breath groups rather than mapping English fragments.
- Make the reveal and CTA sound spoken, not like a press release.
- Confirm accepted readings for product names and acronyms.

### Spanish

- Use neutral, broadly understandable Spanish unless a country is specified.
- Avoid literal English syntax.
- Use audience-facing verbs and natural connectors.
- Confirm whether product terminology remains in English.

## Required files

Create:

```text
scripts/script-zh.md
scripts/script-en.md
scripts/script-ja.md
scripts/script-es.md
```

Each file includes:

- final spoken script
- estimated duration
- pronunciation notes
- verified claim/status notes
- optional alternate hook
- suggested visual proof for each narration beat

## Reference structure

```text
Hook: Your Codex just got a design team.
Routine: If you’ve used AI for design, you know the routine...
Change: Open Design changes that.
Proof: You can actually watch Codex design in real time.
Mechanism: It connects Codex, MCP, and Skills to a real workspace.
Participation: Jump in, comment, tweak, or change direction.
Escalation: The part I’m most excited about is the Team workspace.
Reframe: Codex isn’t just helping with code anymore.
CTA: If you want to check it out, here is where to find it.
```

Do not reuse any product claim without verifying it for the current project.
