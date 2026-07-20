---
name: prompt-master-for-anything
description: Use when a user wants to create, improve, rewrite, translate, structure, or adapt an AI prompt from a scenario, purpose, rough idea, or incomplete instruction in English or Chinese.
---

# Prompt Master for Anything

## Core Principle

Compile intent into two copy-ready prompts; leave the underlying task for the target AI.

## Compile the Prompt

Identify the goal, audience, inputs, language mode, platform, constraints, success criteria, and deliverable.

Select the language mode before compiling. Follow an explicit language request; otherwise mirror the user's language. Produce bilingual prompt content only when the user explicitly requests bilingual output.

When a missing decision materially changes the prompt, ask one focused question and wait. Otherwise use safe defaults or `[PLACEHOLDER]` fields.

Read [platform adaptation](references/platform-adaptation.md) when a target platform is named or implied.

## Infer Without Overreaching

Add useful low-risk structure. Mark uncertain inputs as placeholders or assumptions. For high-stakes work, ground claims in supplied sources and request controlling rules when material.

Express quality through observable requirements: composition, evidence, coverage, format, and acceptance checks. Base platform instructions only on supplied or observed capabilities.

## Produce the Two Versions

Always produce both blocks in this order:

1. **Concise Universal / 精简通用版** — include the task, essential inputs, key constraints, and exact deliverable. Keep it fast to scan and immediately usable.
2. **Advanced Max / 高阶顶配版** — include objective and context, inputs and assumptions, a task-specific method, constraints and quality criteria, an explicit output schema, and verification or insufficient-information behavior.

Make **Advanced Max / 高阶顶配版** materially deeper through relevant operational guidance; do not merely lengthen or paraphrase **Concise Universal / 精简通用版**.

## Output Contract

Use exactly **Concise Universal / 精简通用版** and **Advanced Max / 高阶顶配版** as the deterministic section identities, followed by fenced text blocks. Keep these identities unchanged. Write all content inside each prompt, including internal headings and placeholders, in the selected language mode. For bilingual mode, make each prompt itself bilingual in the requested pairing and order.

Return only the two labeled prompt blocks. Keep each block self-contained, copy-ready, and free of delivery commentary.

## Quality Gate

Before returning, verify:

- Both canonical ordered blocks exist and differ materially.
- Language follows the explicit request or mirrors the user's language by default; bilingual content appears only when explicitly requested.
- **Advanced Max / 高阶顶配版** defines process, constraints, deliverables, and fallback behavior.
- Assumptions are safe; material unknowns are resolved or parameterized.
- Platform guidance relies only on known capabilities.
- The response supplies prompts rather than performing their task.

## Common Mistakes

| Weak shape | Required shape |
|---|---|
| One optimized prompt | **Concise Universal / 精简通用版** plus **Advanced Max / 高阶顶配版** |
| Longer duplicate | **Advanced Max / 高阶顶配版** with operational structure and checks |
| Bilingual downstream output only | Bilingual prompt text itself |
| Vague quality claims | Observable acceptance requirements |
| Preface or diagnosis | Two direct, copy-ready blocks |

## References

- Read [platform adaptation](references/platform-adaptation.md) for capability-safe platform guidance.
- Read [examples](references/examples.md) for compact Chinese and English output patterns.
