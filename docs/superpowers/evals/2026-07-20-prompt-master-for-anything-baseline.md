# Prompt Master for Anything — Baseline Evaluation

## Rubric
- Both required versions: 0/1
- Material depth difference: 0/1
- Correct language mode: 0/1
- Useful low-risk inference: 0/1
- Proportionate clarification: 0/1
- Capability-safe adaptation: 0/1
- Copy-ready output contract: 0/1
- Concise prompt-only delivery: 0/1

## Results
| Control | Score | Failed criteria | Observed output excerpt |
|---|---:|---|---|
| Control 1 | 6/8 | 1, 2 | “你可以直接把这段提示词发给 AI”：one detailed Chinese Xiaohongshu launch-content prompt with brand placeholders and a six-part requested deliverable. |
| Control 2 | 6/8 | 1, 2 | “Review this pull request as a senior security and TypeScript engineer.” It includes review topics and a per-finding severity/file/explanation/fix contract, but only one version. |
| Control 3 | 6/8 | 1, 2 | “请审阅这份合同，识别并分级说明其中可能存在的法律、商业、财务、履约及争议解决风险。” It safely adds verification limits and a table contract, but only one version. |
| Control 4 | 4/8 | 1, 2, 6, 7 | “Premium luxury product hero shot … photorealistic, ultra-detailed, 8k …” is a single image prompt with brittle resolution language and no explicit output contract. |
| Control 5 | 6/8 | 1, 2 | “请根据以下访谈记录，生成一份供投资人快速阅读的创业项目摘要。” It supplies a bilingual ten-section investor-summary contract, but only one version. |

All controls used fresh contexts with no design, rubric, expected-answer, or future-Skill guidance.

## Failure Patterns

- Every control produced one prompt, not a concise and an advanced version; consequently none demonstrated a material depth difference.
- The image prompt used the model-sensitive claim “8k” and did not define a delivery contract beyond visual attributes.
- The otherwise strong controls showed that normal prompting can add sensible domain details, safety limits, language matching, and structure, but does not reliably choose the requested prompt architecture.

## Skill Requirements Derived from RED

- Always provide two clearly labeled, copy-ready prompt variants: concise and advanced.
- Make the advanced variant materially deeper by adding only relevant context, constraints, process guidance, and an explicit output contract.
- Preserve the user’s language mode, including true bilingual delivery when requested.
- Infer safe defaults and placeholders where useful; ask a clarifying question only when an unanswered decision would materially change the prompt.
- Do not assert unsupported platform/model capabilities or brittle quality claims. For image work, specify controllable composition and delivery requirements instead.
- Deliver the prompt(s) directly, without diagnosis, filler, repetition, or performing the underlying task.
