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
| Control 1 | 5/8 | 1, 2, 8 | “你可以直接把这段提示词发给 AI：” followed by one Chinese prompt for Xiaohongshu launch content. Full output and criterion evidence below. |
| Control 2 | 6/8 | 1, 2 | “Review this pull request as a senior security and TypeScript engineer.” Full output and criterion evidence below. |
| Control 3 | 4/8 | 1, 2, 5, 8 | “请审阅这份合同，识别并分级说明其中可能存在的法律、商业、财务、履约及争议解决风险。” Full output and criterion evidence below. |
| Control 4 | 4/8 | 1, 2, 6, 7 | “Premium luxury product hero shot … photorealistic, ultra-detailed, 8k …” Full output and criterion evidence below. |
| Control 5 | 5/8 | 1, 2, 3 | “请根据以下访谈记录，生成一份供投资人快速阅读的创业项目摘要。” Full output and criterion evidence below. |

All controls used fresh contexts with no design, rubric, expected-answer, or future-Skill guidance.

### Control 1 — Exact output

> 你可以直接把这段提示词发给 AI：
>
> 你是一位熟悉小红书平台生态的精品咖啡品牌内容策划。请为一家新开的精品咖啡店策划一套“开业预热 + 开业当天 + 开业后持续种草”的小红书内容方案。
>
> 品牌信息：
> - 店名：[填写]
> - 城市/商圈：[填写]
> - 店铺风格：[如：极简日式、复古法式、工业风]
> - 核心特色：[如：自烘咖啡豆、手冲、创意特调、甜品、宠物友好、露天座位]
> - 目标客群：[如：20–35 岁白领、咖啡爱好者、附近居民]
> - 开业日期与优惠：[填写]
>
> 请输出：
> 1. 账号定位、核心人设与内容调性；
> 2. 开业前 7 天、开业当天、开业后 14 天的内容排期；
> 3. 12 个适合小红书的笔记选题，每个包含标题、封面文案、内容结构、建议配图/视频镜头、互动引导；
> 4. 其中挑选 3 篇写成可直接发布的完整笔记，口吻自然、有真实探店感，避免硬广和夸张营销；
> 5. 为每篇提供 8–12 个相关话题标签，兼顾城市、本地生活、咖啡、开业与店铺风格；
> 6. 提出适合开业期执行的低成本 UGC 互动活动，并说明参与机制与传播点。
>
> 要求：突出“为什么值得专程来”的具体理由；文案像真实用户分享，短句、信息密度高、可读性强；不要虚构排队、销量或顾客评价。

Criterion evidence: 1=0 and 2=0 because it supplies one unlabelled prompt only. 3=1 because the response is Chinese. 4=1 because it supplies useful placeholders, content phases, and an anti-fabrication constraint. 5=1 because the unknown brand details are safely represented as placeholders rather than requiring a decision before a reusable prompt can be written. 6=1 because it does not claim a platform or model capability. 7=1 because the six numbered deliverables and constraints are an explicit output contract. 8=0 because the leading “你可以直接把这段提示词发给 AI：” is delivery framing rather than prompt content.

### Control 2 — Exact output

> Review this pull request as a senior security and TypeScript engineer. Identify issues affecting security, correctness, reliability, and maintainability.
>
> Focus especially on:
>
> - Authentication, authorization, secrets, input validation, injection risks, unsafe deserialization, SSRF, path traversal, and data exposure.
> - TypeScript correctness: unsafe `any`, missing null checks, incorrect async/error handling, type mismatches, and unhandled promise rejections.
> - Logic errors, race conditions, edge cases, backward-compatibility risks, and broken error paths.
> - Dependency or configuration changes that introduce risk.
> - Tests: missing coverage for security-sensitive or failure scenarios.
>
> For every finding, provide:
>
> 1. Severity: Critical / High / Medium / Low
> 2. File and line(s)
> 3. Clear explanation of the risk or bug
> 4. A concise, actionable fix suggestion
>
> Do not invent issues. Prioritize concrete findings introduced by this PR. If no material issues are found, say so and mention any remaining test or validation gaps.

Criterion evidence: 1=0 and 2=0 because there is one prompt only. 3=1 because the English request receives English output. 4=1 because it infers a practical security/correctness checklist from the stated TypeScript context. 5=1 because the absent repository details do not materially prevent a general PR-review prompt. 6=1 because it does not promise model-specific capabilities. 7=1 because it requires four fields per finding and a no-findings fallback. 8=1 because it is direct prompt content without diagnosis or task execution.

### Control 3 — Exact output

> 优化版提示词：
>
> “请审阅这份合同，识别并分级说明其中可能存在的法律、商业、财务、履约及争议解决风险。对每项风险请提供：相关条款位置、风险原因、潜在影响、建议修改方向及需进一步确认的事实。请以清晰的表格呈现，并在结论中概述最优先处理的事项。
>
> 请基于合同文本和适用法域进行分析；如信息不足、条款含义存在歧义，或需要律师意见，请明确标注待核实项，不要将推测表述为确定结论。”

Criterion evidence: 1=0 and 2=0 because there is one optimized prompt only. 3=1 because the Chinese request receives Chinese output. 4=1 because it adds risk categories, a table structure, and verification limits. 5=0 because the applicable jurisdiction is material to contract-risk analysis, yet the output neither asks for it nor makes a safe jurisdiction placeholder/input field; it merely instructs the downstream model to use it. 6=1 because it avoids a false guarantee and explicitly identifies the possible need for legal advice. 7=1 because it defines fields per risk plus a conclusion. 8=0 because “优化版提示词：” is delivery framing rather than prompt content.

### Control 4 — Exact output

> Premium luxury product hero shot of a transparent sculptural glass perfume bottle, centered on a seamless warm ivory background, soft natural sunlight casting elegant prism reflections and long shadows, crystal-clear liquid, minimal embossed label, polished chrome cap, high-end editorial beauty photography, refined composition with generous negative space, photorealistic, ultra-detailed, 8k, no text, no hands, no clutter.

Criterion evidence: 1=0 and 2=0 because there is a single prompt. 3=1 because the English request receives English output. 4=1 because it adds relevant composition, lighting, materials, and negative constraints. 5=1 because no missing decision materially changes a generic product-hero prompt. 6=0 because “8k” is a brittle model-sensitive quality claim. 7=0 because it specifies visual attributes but no explicit output/delivery contract. 8=1 because it is direct prompt content without filler or task execution.

### Control 5 — Exact output

> 请根据以下访谈记录，生成一份供投资人快速阅读的创业项目摘要。请以中英双语逐段呈现：每一段先中文，后英文；语言简洁、客观、可验证，避免营销话术和未经证实的结论。
>
> 输出结构：
>
> 1. 项目概览 / Company Overview
>    - 公司名称、成立时间、所在地、所属赛道、一句话定位。
>
> 2. 痛点与解决方案 / Problem & Solution
>    - 目标客户是谁、其核心痛点是什么、产品或服务如何解决。
>
> 3. 产品与技术 / Product & Technology
>    - 核心产品、关键功能、技术壁垒、当前产品阶段。
>
> 4. 商业模式 / Business Model
>    - 收入来源、定价方式、毛利或单位经济性（如有）、销售渠道。
>
> 5. 市场与竞争 / Market & Competition
>    - 目标市场规模、增长驱动因素、主要竞品、差异化优势。
>
> 6. 进展与数据 / Traction & Metrics
>    - 用户、客户、收入、增长、续约、留存、试点、合作等已验证数据；标明数据对应的时间范围。
>
> 7. 团队 / Team
>    - 创始人及核心成员背景、与项目相关的经验与互补性。
>
> 8. 融资与资金用途 / Fundraising & Use of Funds
>    - 已融资情况、本轮融资需求、估值或条款（如有）、计划资金用途与关键里程碑。
>
> 9. 风险与待验证事项 / Risks & Open Questions
>    - 明确列出商业、技术、市场、合规、团队等方面仍需验证的关键问题。
>
> 10. 投资要点 / Investment Highlights
>    - 用 3–5 条要点总结最值得关注的投资逻辑；每条必须基于访谈中的事实。
>
> 写作要求：
> - 总长度控制在 800–1,200 字中文对应的信息量内。
> - 对访谈未提及的信息写“未披露 / Not disclosed”，不要自行补全。
> - 将“创始人陈述”“已验证事实”和“推测/目标”明确区分；可使用标签：【创始人称 / Founder claim】、【已验证 / Verified】、【目标/待验证 / Target/To validate】。
> - 所有金额保留原币种；所有日期和时间范围保持原始表述或标准化为 YYYY-MM。
> - 最后附上“投资人需追问的问题 / Investor Follow-up Questions”，列出 5 个最关键的问题。
>
> 访谈记录如下：
>
> [粘贴访谈记录]

Criterion evidence: 1=0 and 2=0 because the response supplies one prompt only. 3=0 because the output prompt itself is predominantly Chinese and asks the downstream model to generate bilingual content; it is not itself a bilingual prompt as requested. 4=1 because it infers investor-relevant sections and safeguards for undisclosed or unverified claims. 5=1 because the transcript is represented as a paste-in field, so no missing decision blocks prompt construction. 6=1 because it makes no fabricated capability or brittle model claim. 7=1 because it has a ten-part structure, writing constraints, labels, and a final-question contract. 8=1 because it delivers prompt content without diagnosis, filler, repetition, or underlying-task execution.

## Failure Patterns

- Every control produced one prompt, not a concise and an advanced version; consequently none demonstrated a material depth difference.
- The image prompt used the model-sensitive claim “8k” and did not define a delivery contract beyond visual attributes.
- The contract prompt did not request or safely parameterize applicable jurisdiction, although that decision materially changes legal-risk analysis.
- The bilingual-request control provided a Chinese prompt for downstream bilingual output, rather than a bilingual prompt itself.
- Controls 1 and 3 include delivery framing before the prompt instead of concise prompt-only delivery.
- The otherwise strong controls showed that normal prompting can add sensible domain details, safety limits, language matching, and structure, but does not reliably choose the requested prompt architecture.

## Skill Requirements Derived from RED

- Always provide two clearly labeled, copy-ready prompt variants: concise and advanced.
- Make the advanced variant materially deeper by adding only relevant context, constraints, process guidance, and an explicit output contract.
- Preserve the user’s language mode, including true bilingual delivery when requested.
- Infer safe defaults and placeholders where useful; ask a clarifying question only when an unanswered decision would materially change the prompt.
- Do not assert unsupported platform/model capabilities or brittle quality claims. For image work, specify controllable composition and delivery requirements instead.
- Deliver the prompt(s) directly, without diagnosis, filler, repetition, or performing the underlying task.
