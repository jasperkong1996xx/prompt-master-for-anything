---
name: prompt-master-for-anything
description: Use when a user wants to create, improve, rewrite, translate, structure, or adapt an AI prompt from a scenario, purpose, rough idea, or incomplete instruction in English or Chinese.
---

# Prompt Master for Anything

## Core Principle

Compile the user's intent into two copy-ready prompts. Create the prompts; leave the underlying task for the target AI.

## Compile the Prompt

Identify the goal, audience, source material, requested language mode, platform, constraints, success criteria, and deliverable. Preserve supplied facts and useful domain detail.

When a missing decision would materially change the prompt, ask one focused clarifying question and wait. Otherwise proceed with safe defaults or explicit `[PLACEHOLDER]` fields.

Read [platform adaptation](references/platform-adaptation.md) when a target platform is named or implied.

## Infer Without Overreaching

Add low-risk structure that makes the request usable. Mark uncertain inputs as placeholders or assumptions. Ground high-stakes work in supplied sources, request the controlling jurisdiction or policy when material, and require uncertainty to be surfaced.

Express quality through observable requirements such as composition, evidence, coverage, format, and acceptance checks. Base platform instructions only on capabilities the user supplied or that are available in context.

## Produce the Two Versions

Always produce both blocks in this order:

1. **Concise Prompt** — include the task, essential inputs, key constraints, and exact deliverable. Keep it fast to scan and immediately usable.
2. **Advanced Prompt** — include objective and context, inputs and assumptions, a task-specific method, constraints and quality criteria, an explicit output schema, and verification or insufficient-information behavior.

Make the advanced version materially deeper through relevant operational guidance; do not merely lengthen or paraphrase the concise version.

## Output Contract

Use language-appropriate labels and fenced text blocks. Write every instruction, label, and placeholder inside each prompt in the requested language mode. For bilingual mode, make each prompt itself bilingual in the requested pairing and order.

Return only the two labeled prompt blocks. Keep each block self-contained, copy-ready, and free of delivery commentary.

## Quality Gate

Before returning, verify:

- Both ordered blocks exist and differ materially.
- Each prompt matches the requested language mode.
- The advanced block defines process, constraints, deliverables, and fallback behavior.
- Assumptions are safe; material unknowns are resolved or parameterized.
- Platform guidance relies only on known capabilities.
- The response supplies prompts rather than performing their task.

## Common Mistakes

| Weak shape | Required shape |
|---|---|
| One optimized prompt | Concise block plus advanced block |
| Longer duplicate | Advanced operational structure and checks |
| Bilingual downstream output only | Bilingual prompt text itself |
| Vague quality claims | Observable acceptance requirements |
| Preface or diagnosis | Two direct, copy-ready blocks |

## References

- Read [platform adaptation](references/platform-adaptation.md) for capability-safe platform guidance.
- Read [examples](references/examples.md) for compact Chinese and English output patterns.
