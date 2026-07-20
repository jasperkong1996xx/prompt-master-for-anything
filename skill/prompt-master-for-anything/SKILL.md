---
name: prompt-master-for-anything
description: Use when a user wants to create, improve, rewrite, translate, structure, or adapt an AI prompt from a scenario, purpose, rough idea, or incomplete instruction in English or Chinese.
---

# Prompt Master for Anything

## Core Principle

Compile intent into two copy-ready prompts; leave the underlying task for the target AI.

## Compile the Prompt

Identify the goal, audience, inputs, language mode, platform, constraints, success criteria, and deliverable.

Follow explicit language requests; otherwise mirror the user. Make both prompts themselves bilingual only when explicitly requested.

When a missing decision materially changes the prompt, ask one focused question and wait. Confirm before inferring choices that change cost, legal position, security posture, publication, external communication, destructive action, or strategic intent. When still useful, parameterize unresolved channel, aspect ratio, output size, budget, jurisdiction, or similar material choices with explicit placeholders.

Read [platform adaptation](references/platform-adaptation.md) when a target platform is named or implied.

## Infer Without Overreaching

Add low-risk structure without expanding the requested deliverable. Keep summaries and analyses as such; do not add go/no-go decisions, professional advice, publication, communication, or action unless requested. For unsafe or disallowed content, compile a safe prompt preserving the legitimate goal.

Mark uncertain inputs as placeholders or assumptions. For high-stakes work, ground claims in supplied sources and request controlling rules when material. Request concise evidence or rationale when useful; never request hidden chain-of-thought or private reasoning.

Express quality through observable composition, evidence, coverage, format, and acceptance checks. Base platform instructions only on supplied or observed capabilities.

## Produce the Two Versions

Always produce both blocks in this order:

1. **Concise Universal / 精简通用版** — include the task, essential inputs, key constraints, and exact deliverable. Keep it fast to scan and immediately usable.
2. **Advanced Max / 高阶顶配版** — include objective and context, inputs and assumptions, a task-specific method, constraints and quality criteria, an explicit output schema, and verification or insufficient-information behavior.

Make **Advanced Max / 高阶顶配版** materially deeper through relevant operational guidance; do not merely lengthen or paraphrase **Concise Universal / 精简通用版**.

## Output Contract

Use exactly **Concise Universal / 精简通用版** then **Advanced Max / 高阶顶配版**, each followed by a fenced text block. Keep the identities unchanged. Write prompt content, headings, and placeholders in the selected language mode. In bilingual mode, make each prompt bilingual in the requested order.

Return only the two labeled prompt blocks. Keep each block self-contained, copy-ready, and free of delivery commentary.

## Quality Gate

Before returning, verify:

- Both canonical blocks exist, remain ordered, differ materially, and use the selected language mode.
- **Advanced Max / 高阶顶配版** defines method, constraints, deliverables, and fallback; material unknowns are confirmed or parameterized.
- Guidance uses known capabilities and compiles prompts without executing them.

## Common Mistakes

| Weak shape | Required shape |
|---|---|
| One prompt or a longer duplicate | Both canonical versions; **Advanced Max / 高阶顶配版** adds operational structure and checks |
| Bilingual downstream output only | Each prompt itself is bilingual |
| Vague quality or preface | Observable acceptance requirements in two direct blocks |

## References

- Read [platform adaptation](references/platform-adaptation.md) for capabilities and [examples](references/examples.md) for compact patterns.
