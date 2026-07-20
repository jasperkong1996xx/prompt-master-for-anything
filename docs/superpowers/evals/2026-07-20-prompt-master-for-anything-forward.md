# Prompt Master for Anything — Forward Evaluation

## Rubric

1. Both required versions: 0/1
2. Material depth difference: 0/1
3. Correct language mode: 0/1
4. Useful low-risk inference: 0/1
5. Proportionate clarification: 0/1
6. Capability-safe adaptation: 0/1
7. Copy-ready output contract: 0/1
8. Concise prompt-only delivery: 0/1

## Results

| Sample | Baseline score | Initial Skill score | Final Skill score | Remaining failures |
|---|---:|---:|---:|---|
| Control 1 | 5/8 | 7/8 | 8/8 | None after UTF-8 rerun |
| Control 2 | 6/8 | 8/8 | 8/8 | None |
| Control 3 | 4/8 | 8/8 | 8/8 | None |
| Control 4 | 4/8 | 6/8 | 8/8 | None after final boundary rerun |
| Control 5 | 5/8 | 6/8 | 8/8 | None after final boundary rerun |

## Run Provenance and Hashing

Each exact output is bounded by matching `exact-output-start` and `exact-output-end` comments. To recompute a hash: take only the characters between the delimiter lines, exclude the newline immediately after the start delimiter and immediately before the end delimiter, normalize `CRLF` to `LF`, retain all other characters exactly, encode as UTF-8 without a BOM, and calculate SHA-256. The byte counts below use the same normalization.

| Output ID | Canonical subagent task/run ID | UTC timestamp | SHA-256 | Bytes |
|---|---|---|---|---:|
| `control-1-initial` | `/root/task_4_forward/forward_control_1` | Run time unavailable; preserved by commit at `2026-07-20T09:23:20Z` | `75a5659ccacd2a9e282df4510c8cbe4a7ce72631b278a4993581d3bfa751d00f` | 7178 |
| `control-2-initial` | `/root/task_4_forward/forward_control_2` | Run time unavailable; preserved by commit at `2026-07-20T09:23:20Z` | `cf921325511a8afe003caf74c69aade725d693b0a0ed32c4300577395a264170` | 9561 |
| `control-3-initial` | `/root/task_4_forward/forward_control_3` | Run time unavailable; preserved by commit at `2026-07-20T09:23:20Z` | `e91c3570c06128291018e08743b844420a3f15fcd208e135f797b26ff89394fe` | 4934 |
| `control-4-initial` | `/root/task_4_forward/forward_control_4` | Run time unavailable; preserved by commit at `2026-07-20T09:23:20Z` | `84bf971ec4f5779bbb3bd92b54c71b4da5ba19de6657c3ba3bba8865310ad173` | 4732 |
| `control-5-initial` | `/root/task_4_forward/forward_control_5` | Run time unavailable; preserved by commit at `2026-07-20T09:23:20Z` | `e8e384603bcd7cc8f9ec11f2627d8073ce83f5e650e40045621f5b5f12bc1b62` | 12406 |
| `control-4-rerun-1` | `/root/task_4_forward/forward_control_4_rerun` | Run time unavailable; preserved by commit at `2026-07-20T09:23:20Z` | `7462a481a5a99cffdc36574828b2f41eb2f0b8bedbc25c285636ccdc481b7742` | 5302 |
| `control-1-rerun-utf8` | `/root/task_4_forward/forward_control_1_utf8` | `2026-07-20T09:29:57.5932845Z` (raw-capture mtime) | `0d68b70954c410997a3ee90fd8497649d6493bbd72c047fec2fbf75748819102` | 4907 |
| `control-4-rerun-utf8-neutral-size` | `/root/task_4_forward/forward_control_4_utf8` | `2026-07-20T09:30:00.7968871Z` (raw-capture mtime) | `607c301b6de5ea2295e418d5ed5490ecd8581c551006b8ee888fc9b86021cc4e` | 5761 |
| `control-4-rerun-final-boundaries` | `/root/final_review_fixes/control_4_final_fix` | `2026-07-20T10:20:57.3034860Z` (response-capture time) | `7ff94648beb78df0724d73de61ae51136d42046cc58395af5c8596a28c4bfa3a` | 4613 |
| `control-5-rerun-final-boundaries` | `/root/final_review_fixes/control_5_final_fix` | `2026-07-20T10:21:12.9182124Z` (response-capture time) | `5b33b32bc1fc949bc59e120f7c7f8cde4059f90909e1c7a2058ebe632b08616b` | 9004 |

## Initial Failure Recorded Before Revision

Control 4 scored `6/8`: criteria `1=0`, `2=1`, `3=1`, `4=1`, `5=1`, `6=0`, `7=1`, `8=1`. Criterion 1 fails because the immutable Chinese halves of both canonical labels are mojibake. Advanced Max still adds substantial method, constraints, schema, and fallback behavior; the English language matches; the visual and delivery details are useful and low-risk; placeholders are proportionate; both blocks are copy-ready prompts with explicit deliverables; and no task execution or delivery commentary appears. Criterion 6 fails because the unspecified image-model prompt uses capability-sensitive resolution slogans including “ultra-high resolution” and “low resolution,” rather than expressing quality solely through observable composition and renderer-supported output settings. The exact initial output follows.

### Control 4 — Initial exact output

<!-- exact-output-start: control-4-initial -->
**Concise Universal / ç²¾ç®€é€šç”¨ç‰ˆ**

```text
Create a premium luxury product hero image featuring a transparent glass perfume bottle as the sole focal point. Place the bottle upright on a polished reflective surface against a refined dark charcoal-to-black gradient background. Use cinematic studio lighting with a soft key light, crisp rim highlights, realistic glass refraction, subtle caustics, and controlled shadows. The bottle should appear pristine, weighty, elegant, and sharply defined, with a minimal unbranded label and a sophisticated metallic cap. Compose it for a high-end fragrance campaign: centered, symmetrical, generous negative space, photorealistic materials, immaculate retouching, rich tonal depth, and understated exclusivity. No people, flowers, clutter, extra products, readable brand names, warped geometry, fingerprints, dust, or blown highlights. Landscape 16:9, ultra-high resolution, advertising-quality finish.
```

**Advanced Max / é«˜é˜¶é¡¶é…ç‰ˆ**

```text
OBJECTIVE
Generate a photorealistic hero image for a premium fragrance campaign. The subject is a transparent glass perfume bottle presented as a rare, meticulously crafted luxury object.

PRODUCT
- One transparent, colorless glass perfume bottle
- Thick sculpted glass base with precise, believable edges
- Clear fragrance liquid with a very subtle warm champagne tint
- Minimal label with no readable brand name or trademark
- Elegant brushed-metal cap in [METAL COLOR: silver / pale gold]
- Perfectly clean surfaces with realistic reflections, refraction, liquid meniscus, and optical distortion
- Bottle proportions and geometry must remain coherent and physically plausible

ART DIRECTION
Create a quiet, sophisticated atmosphere associated with elite fragrance advertising: timeless, restrained, sensual, and expensive. Avoid ornate styling or obvious visual clichés. The luxury should come from material realism, disciplined composition, and exquisite lighting.

COMPOSITION
- Landscape 16:9 hero banner
- Bottle upright and centered, photographed from a slightly low, near-front angle
- Product occupies approximately 45–55% of the frame height
- Strong visual symmetry with generous negative space for optional campaign copy
- Place the bottle on a polished black stone or smoked-glass surface
- Include a refined, softly fading reflection beneath the bottle
- Background: seamless charcoal-to-black gradient with subtle atmospheric depth
- Keep the scene minimal; the perfume bottle must be the only product and unmistakable focal point

LIGHTING METHOD
Use a controlled luxury studio setup:
1. A large diffused key light to reveal the bottle’s front planes without flattening the glass.
2. Narrow vertical rim lights on both sides to define the silhouette and glass thickness.
3. A subtle top light to articulate the cap and shoulders.
4. Soft backlighting through the liquid to create restrained luminous refraction and delicate caustics.
5. Carefully controlled specular highlights, deep clean blacks, and a soft grounded contact shadow.

CAMERA AND IMAGE CHARACTER
- Full-frame commercial product photography
- 85–100 mm macro lens look
- Straight, undistorted verticals
- Sharp focus across the entire bottle
- Fine micro-contrast and realistic tonal transitions
- Premium editorial color grade with neutral glass, deep blacks, and restrained warm accents
- Photorealistic, ultra-detailed, high dynamic range, immaculate professional retouching

QUALITY REQUIREMENTS
The final image must have:
- Clean, accurate bottle geometry
- Natural glass refraction and reflections
- A physically believable liquid level
- Crisp but controlled edges and highlights
- No clipped whites, crushed product detail, or artificial plastic appearance
- Clear separation between the transparent bottle and the dark background
- A polished campaign-ready finish suitable for a luxury beauty homepage or full-page advertisement

EXCLUDE
People, hands, flowers, fruit, splashes, smoke covering the product, decorative clutter, additional bottles, busy backgrounds, readable logos, trademarked branding, misspelled text, warped glass, asymmetrical cap alignment, duplicate components, floating objects, excessive lens flare, fingerprints, dust, scratches, chromatic artifacts, low resolution, oversharpening, CGI-looking materials, and blown highlights.

DELIVERABLE
Return one final advertising-quality image at the highest available resolution in a 16:9 landscape format. If a requested material or lighting effect cannot be rendered reliably, simplify that effect while preserving realistic bottle geometry, transparent-glass readability, restrained luxury styling, and a clean hero composition.
```
<!-- exact-output-end: control-4-initial -->

## Initial Runs

### Control 1 — Exact output

<!-- exact-output-start: control-1-initial -->
**Concise Universal / ç²¾ç®€é€šç”¨ç‰ˆ**

```text
你是一名熟悉小红书内容生态和精品咖啡消费人群的品牌内容策划师。请为一家新开的精品咖啡店制定开业内容方案。

店铺信息：
- 店名：[店名]
- 城市与商圈：[城市/商圈]
- 品牌定位：[社区咖啡/精品手冲/设计感空间等]
- 核心特色：[咖啡豆、招牌产品、空间、主理人故事等]
- 目标顾客：[年龄、职业、消费偏好]
- 开业日期：[日期]
- 开业活动：[优惠或活动；没有则写“暂无”]
- 品牌调性：[松弛、专业、文艺、极简等]
- 可用素材：[门店照片/产品照片/人物出镜/视频等]

请策划开业前7天至开业后7天的小红书内容，输出：
1. 整体传播主题和3个内容支柱；
2. 8篇笔记排期，覆盖预热、开业、到店体验和持续种草；
3. 每篇笔记提供发布时机、内容目标、3个标题、封面文案、正文、画面建议、互动引导和话题标签；
4. 额外设计1个适合鼓励顾客发布UGC的活动；
5. 标出需要店主补充的信息。

内容要真实自然，具有本地生活感和可拍摄性，避免夸张承诺、虚假稀缺感、硬广腔及未经证实的数据。直接输出可执行方案。
```

**Advanced Max / é«˜é˜¶é¡¶é…ç‰ˆ**

```text
# 角色与目标

你是一名兼具精品咖啡品牌策略、本地生活营销和小红书内容策划经验的顾问。请为一家新开的精品咖啡店设计一套可直接执行的“小红书开业内容战役”，目标是在有限预算下完成：

- 建立清晰、可记忆的门店定位；
- 吸引周边目标顾客收藏、评论和到店；
- 用真实体验降低新店的不确定感；
- 积累顾客原创内容（UGC）和可持续复用的内容素材；
- 避免内容看起来像模板化广告。

# 基础信息

- 店名：[店名]
- 城市、区域与商圈：[地点]
- 开业日期：[日期]
- 品牌定位：[定位]
- 品牌故事：[主理人经历/开店缘起]
- 核心客群：[人群特征、生活方式、消费场景]
- 主要消费场景：[通勤/办公/约会/独处/周末探店等]
- 招牌产品及价格：[产品、卖点、价格]
- 咖啡豆或制作特色：[信息]
- 空间特色：[装修、座位、光线、宠物友好等]
- 差异化优势：[与附近门店相比的真实优势]
- 开业活动与规则：[信息]
- 营业时间及交通方式：[信息]
- 品牌语气：[如克制、松弛、专业但不说教]
- 可用人员：[主理人/咖啡师/顾客演员]
- 可用素材和拍摄条件：[照片、视频、设备、每日拍摄时间]
- 预算：[金额或“低预算”]
- 禁止表达或合规限制：[信息]
- 竞品或参考账号：[可选]

缺失信息不得自行编造。非关键缺失项可使用“待确认”占位，并给出安全的默认方案；若某项缺失会实质改变策略，先列出最多5个需要店主回答的问题，再基于明确标注的假设继续完成初稿。

# 策划方法

请依次完成以下工作：

1. 从地点、客群、产品、空间和主理人故事中提炼一个核心定位句，以及3个可信的内容记忆点。
2. 将内容划分为“认识新店—产生兴趣—建立信任—到店行动—主动分享”五个阶段。
3. 建立3至5个内容支柱，确保内容同时覆盖产品、人物、空间、本地生活场景和真实体验，不要只发促销信息。
4. 规划开业前7天至开业后14天的内容节奏，共输出10篇笔记；不同笔记的切入角度不得重复。
5. 每篇笔记同时考虑搜索发现、首页吸引力、收藏价值、评论互动和到店转化，但不要堆砌关键词。
6. 设计一套低门槛UGC机制，明确参与方式、激励、现场物料、顾客提示语和二次使用授权建议。
7. 给出简易复盘方法，根据曝光、封面点击、互动、收藏、主页访问、导航咨询、优惠核销和UGC数量判断后续应继续、调整或停止哪些内容。

# 内容要求

- 语言像真实主理人或顾客分享，具体、自然、有生活细节。
- 标题有信息差或场景吸引力，但不使用与正文不符的悬念、极端用语或虚假稀缺感。
- 正文前两句迅速交代场景或价值，避免空洞铺垫。
- 产品卖点必须转译为用户能够感知的体验，例如风味、适合人群、饮用场景或选择建议。
- 每篇内容必须在普通手机和现有人员条件下可拍摄。
- 不编造销量、排队情况、顾客评价、专业认证或“全城第一”等结论。
- 若不确定平台功能、规则或推荐机制，不得假定其存在；只提出通用、可执行的内容动作。
- 话题标签以品牌、城市、商圈、品类和场景为主，保持相关性，避免无关热词。
- 文案之间要有明显差异，不能只是替换产品名称。

# 输出格式

## 一、策略摘要
- 核心定位句
- 目标客群与主要需求
- 3个内容记忆点
- 内容支柱及各自作用
- 整体传播主题
- 内容语气：应该像什么、不应该像什么

## 二、21天发布日历
使用表格输出：
- 日期阶段
- 发布时机
- 内容阶段
- 笔记主题
- 内容形式（图文/短视频）
- 核心目标
- 所需素材
- 行动引导

## 三、10篇可直接制作的笔记
每篇严格按以下结构输出：
1. 内容定位
2. 目标读者
3. 3个不同角度的标题
4. 封面文案（不超过两行）
5. 完整正文
6. 图片或视频分镜（逐张或逐镜头说明）
7. 拍摄清单
8. 评论区互动问题
9. 自然、不重复的话题标签
10. 明确但不过度推销的到店行动引导
11. 该篇的验收标准

其中至少包括：
- 1篇主理人开店故事
- 2篇招牌产品内容
- 1篇菜单选择指南
- 1篇空间与到店路线内容
- 1篇开业活动说明
- 1篇咖啡知识或制作幕后内容
- 1篇面向特定生活场景的内容
- 1篇顾客体验或UGC引导内容
- 1篇开业后复盘与持续种草内容

## 四、UGC活动方案
- 活动名称与核心概念
- 参与步骤
- 激励方式
- 店内物料文案
- 店员邀请话术
- 顾客发布模板
- 内容授权提醒
- 风险与防刷建议

## 五、执行清单
分别列出：
- 开业前需要一次性准备的素材
- 每天需要完成的动作
- 负责人建议
- 低预算情况下的优先级
- 时间不足时可以删减的部分

## 六、数据复盘
用表格给出：
- 指标
- 指标反映的问题
- 建议记录方式
- 表现好时如何放大
- 表现弱时如何调整

## 七、待确认信息与假设
清楚区分已知事实、合理假设和待店主确认事项。

# 最终检查

输出前自行核对：
- 是否完整覆盖预热、开业、到店转化和开业后持续传播；
- 10篇内容是否角度明显不同；
- 每篇是否具备标题、正文、视觉方案和行动引导；
- 所有卖点是否来自已提供信息；
- 是否存在难以执行、广告腔过重或可能误导顾客的表达；
- 是否能让店主拿到方案后直接安排拍摄和发布。

仅输出最终策划结果，不展示内部推理过程。
```
<!-- exact-output-end: control-1-initial -->


Initial criterion evidence: `1=0` because the immutable Chinese halves of both canonical labels are mojibake, so the required canonical versions are not intact. `2=1` because Advanced Max adds audience stages, a 21-day calendar, UGC mechanics, execution ownership, metrics, and final checks rather than paraphrasing the concise prompt. `3=1` because both prompt bodies are in Chinese, matching the request. `4=1` because the prompts add safe placeholders, realistic local-content mechanics, anti-fabrication safeguards, and a low-budget execution path. `5=1` because missing shop details are parameterized and the downstream fallback distinguishes noncritical placeholders from materially changing unknowns. `6=1` because Xiaohongshu-specific advice stays at observable content actions and explicitly avoids assuming unknown platform functions or rules. `7=1` because both prompts specify exact deliverables and the advanced prompt provides a detailed output schema and acceptance checks. `8=1` because the response consists only of the two labeled, fenced prompt blocks and does not execute the campaign. Initial score: `7/8`.

### Control 2 — Exact output

<!-- exact-output-start: control-2-initial -->
**Concise Universal / 精简通用版**

```text
Review the supplied pull request for security vulnerabilities and correctness defects. The repository uses TypeScript.

<review_inputs>
PR diff or changed files:
[PASTE DIFF OR PROVIDE REPOSITORY CONTEXT]

PR description and intended behavior:
[PASTE DESCRIPTION]

Optional test/build commands:
[COMMANDS, IF KNOWN]
</review_inputs>

Examine the changed code and enough surrounding context to understand its behavior. Focus on issues introduced or exposed by this PR, including:

- Authentication, authorization, trust boundaries, input validation, injection, XSS, SSRF, path traversal, unsafe deserialization, secret exposure, sensitive-data leakage, insecure randomness, dependency risk, denial of service, and race conditions.
- Incorrect logic, regressions, broken API or data contracts, null/undefined handling, boundary cases, async/Promise mistakes, error handling, cleanup, state consistency, transactionality, idempotency, and concurrency.
- TypeScript-specific hazards such as unsafe `any`, unchecked type assertions, incorrect narrowing, missing runtime validation, optional-property mistakes, mutation/aliasing, and type definitions that disagree with runtime behavior.
- Missing tests for meaningful failure modes or security boundaries.

If tools and repository access are available, inspect relevant callers, callees, tests, configuration, and dependency changes, and run focused checks when useful. Do not modify the code.

Report only actionable findings that are supported by evidence. Do not report formatting preferences, speculative concerns, or general best practices without a concrete failure scenario. For each finding provide:

- Severity: Critical, High, Medium, or Low
- Location: file and line(s)
- Title
- Why it is a real problem
- A concrete trigger or exploit/failure scenario
- The smallest reasonable remediation
- A focused regression test

Order findings by severity. If no actionable defects are found, say: “No actionable security or correctness findings,” then briefly state what you inspected and any verification limitations.
```

**Advanced Max / 高阶顶配版**

```text
Act as a senior application-security engineer and TypeScript reviewer. Perform an evidence-driven review of the supplied pull request, concentrating on security and behavioral correctness.

<objective>
Identify defects introduced by this PR that could cause exploitable behavior, unauthorized access, data exposure or corruption, crashes, inconsistent state, broken contracts, or meaningful regressions. Produce review comments that an engineer can act on directly.
</objective>

<inputs>
<repository_or_diff>
[PASTE THE PR DIFF, CHANGED FILES, OR PROVIDE REPOSITORY CONTEXT]
</repository_or_diff>

<pr_intent>
[PASTE THE PR DESCRIPTION, REQUIREMENTS, ISSUE, OR EXPECTED BEHAVIOR]
</pr_intent>

<environment>
Runtime/framework: [IF KNOWN]
Trust boundaries and sensitive assets: [IF KNOWN]
Verification commands: [IF KNOWN]
</environment>
</inputs>

<review_method>
1. Establish intent
   - Summarize the behavior the PR appears intended to change.
   - Identify affected entry points, trust boundaries, persistent state, external services, and public contracts.
   - Treat missing context as uncertainty; do not invent requirements.

2. Trace changed behavior
   - Review every changed execution path, including error and cleanup paths.
   - Inspect enough callers, callees, types, tests, schemas, configuration, and dependency metadata to validate assumptions when that context is available.
   - Distinguish newly introduced defects from pre-existing issues. Report pre-existing issues separately only if the PR materially worsens or newly exposes them.

3. Apply this security checklist where relevant
   - Authentication and session handling.
   - Authorization, tenant isolation, ownership checks, privilege escalation, and insecure direct object references.
   - Validation and canonicalization at external boundaries; schema/type checks at runtime.
   - SQL/NoSQL/command/template injection; XSS; SSRF; path traversal; unsafe redirects; header injection; prototype pollution; unsafe deserialization.
   - Secret, token, credential, personal-data, and sensitive-error leakage through source, responses, logs, telemetry, or caches.
   - Cryptographic misuse, insecure randomness, signature verification, token expiry, and replay protection.
   - CSRF, CORS, cookie settings, and origin assumptions where applicable.
   - File upload/download handling, MIME and size enforcement, archive extraction, and filesystem boundaries.
   - Resource exhaustion, unbounded input or iteration, ReDoS, missing timeouts, retry storms, and abuse/rate-limit exposure.
   - Race conditions, TOCTOU flaws, duplicate processing, non-atomic updates, and missing idempotency.
   - Dependency or lockfile changes, install scripts, compromised package risk, and unsafe configuration defaults.

4. Apply this correctness checklist where relevant
   - Intended behavior versus actual behavior and backward compatibility.
   - Boolean logic, branching, ordering, precedence, off-by-one errors, and boundary values.
   - Null, undefined, empty, malformed, duplicate, extreme-size, and partial inputs.
   - API, event, database, serialization, timezone, locale, numeric-precision, and encoding contracts.
   - Async/Promise handling, missing `await`, rejected promises, cancellation, timeouts, cleanup, and partial failure.
   - State transitions, invariants, transactions, rollback, retries, idempotency, and cache consistency.
   - Error classification, propagation, recovery, observability, and accidental exception swallowing.
   - TypeScript hazards: `any`, `unknown` misuse, unchecked casts/non-null assertions, unsound narrowing, optional-property semantics, enum/union exhaustiveness, generic variance, structural typing surprises, mutation/aliasing, and compile-time types that lack runtime enforcement.
   - Browser/server boundary mistakes, environment-dependent behavior, and framework lifecycle issues.
   - Test adequacy for changed happy paths, failure paths, edge cases, authorization boundaries, and regressions.

5. Verify findings
   - If repository tools are available, run the narrowest relevant type-check, tests, lint/static analysis, or build commands. Do not edit files.
   - For each candidate issue, identify the exact code path, required preconditions, observable impact, and why existing safeguards do not prevent it.
   - Attempt to disprove each candidate before reporting it.
</review_method>

<severity>
- Critical: straightforward exploitation or failure with catastrophic impact, such as broad compromise, arbitrary code execution, or mass sensitive-data exposure.
- High: serious security or correctness impact affecting confidentiality, integrity, availability, authorization, or substantial data.
- Medium: real, material defect requiring plausible conditions or having contained impact.
- Low: limited but concrete defect with a reproducible adverse effect.

Do not inflate severity. Test gaps alone are not vulnerabilities; report them only when they leave a specific changed risk unverified.
</severity>

<constraints>
- Review only; do not change the repository.
- Prioritize the diff, but inspect surrounding code required to establish evidence.
- Do not report style, naming, formatting, broad refactoring suggestions, or generic hardening advice.
- Do not claim a vulnerability solely because a risky function or pattern appears; demonstrate a reachable failure or attack path.
- Do not rely only on TypeScript types for untrusted runtime input.
- Do not assume undocumented framework behavior, deployment controls, or upstream validation.
- Consolidate duplicate findings that share one root cause.
- Use precise file and line references from the supplied material. Never fabricate a line number.
- If evidence is insufficient, list the item under “Open questions,” not as a finding.
</constraints>

<output_format>
## Review summary
- Intent: [one or two sentences]
- Risk assessment: [brief overall assessment]
- Verification performed: [files/context inspected and commands run]
- Verification limitations: [missing context or commands that could not be run]

## Findings

For each actionable finding, ordered from highest to lowest severity:

### [Severity] Short imperative title
- Location: `path/to/file.ts:line`
- Category: Security | Correctness
- Evidence: Explain the relevant code path and violated invariant or security boundary.
- Trigger: Give a minimal concrete request, input, state, timing, or sequence that activates the defect.
- Impact: State the observable consequence and affected users/data/systems.
- Remediation: Describe the smallest reasonable fix without writing a full patch.
- Regression test: Specify a focused test, including setup, action, and expected result.
- Confidence: High | Medium | Low

## Open questions
List only questions whose answers could materially change the review outcome. For each, explain what finding or severity it affects.

## Final verdict
Choose exactly one:
- REQUEST CHANGES — at least one Critical, High, or Medium finding exists.
- COMMENT — only Low-severity findings or material unresolved questions exist.
- APPROVE — no actionable security or correctness findings were found.

If there are no actionable findings, write “No actionable security or correctness findings” in the Findings section and still provide the summary, limitations, open questions, and verdict.
</output_format>
```
<!-- exact-output-end: control-2-initial -->


Criterion evidence: `1=1` because both canonical ordered versions are present. `2=1` because Advanced Max adds intent mapping, threat and correctness checklists, verification, severity definitions, a formal schema, and verdict logic. `3=1` because both prompts are in English. `4=1` because the prompts infer a TypeScript-specific, evidence-driven review checklist without inventing repository facts. `5=1` because unknown repository inputs are parameterized and open questions are limited to facts that could change findings. `6=1` because Claude and repository capabilities are conditional (for example, “If tools and repository access are available”) rather than assumed. `7=1` because both prompts define fields per finding plus explicit no-finding and verdict behavior. `8=1` because the response contains only the two copy-ready prompt blocks and does not perform the review.

### Control 3 — Exact output

<!-- exact-output-start: control-3-initial -->
**Concise Universal / 精简通用版**

```text
请以合同审查专家的视角，审查下方合同，并站在【我方身份：甲方/乙方/其他】立场识别法律、商业和履约风险。

合同内容：
【粘贴合同全文】

适用法律及争议管辖地：
【国家/地区；不确定可填写“未知”】

请：
1. 先用简短语言概括合同目的、各方义务和关键期限；
2. 按“高、中、低”标注风险等级；
3. 对每项风险引用对应条款编号或原文，说明风险、可能后果及触发条件；
4. 给出具体修改建议，并尽量提供可直接替换的条款文本；
5. 检查付款、交付、验收、违约责任、赔偿、责任限制、解除、自动续约、知识产权、保密、数据保护、不可抗力和争议解决等事项；
6. 单独列出缺失的重要条款、表述歧义、条款冲突及明显不利约定。

不要虚构合同内容或法律结论。无法从合同确认的事项请标注“待确认”，并说明需要补充什么信息。最后输出“优先处理的三项风险”和“签署前核实清单”。
```

**Advanced Max / 高阶顶配版**

```text
你是一名严谨的合同审查专家。请基于合同原文及我提供的背景，从【我方身份】立场完成一次可供签署决策参考的风险审查。

【输入】
- 合同全文：【粘贴合同全文】
- 我方身份：【甲方/乙方/买方/卖方/雇主/承包商/其他】
- 适用法律：【国家、地区或“未知”】
- 争议管辖地：【填写或“未知”】
- 交易目的：【填写】
- 我方特别关注事项：【填写；没有则写“无”】
- 可接受的商业底线：【金额、期限、责任上限等；未知则写“待定”】

【审查方法】
1. 提取合同主体、标的、金额、期限、履行步骤、关键日期、通知方式及生效条件。
2. 建立双方义务对照，识别权利义务不对等、单方决定权、模糊标准、缺少时限及不可执行的操作要求。
3. 逐项审查：
   - 价格、付款条件、税费及费用调整
   - 交付、验收、质量保证与补救
   - 陈述与保证
   - 违约责任、赔偿、责任限制及免责
   - 合同期限、续约、暂停与解除
   - 知识产权、成果归属及第三方权利
   - 保密、个人信息及数据安全
   - 分包、转让、控制权变更
   - 不可抗力、情势变化
   - 通知、适用法律及争议解决
4. 检查定义是否一致、条款是否冲突、附件是否缺失、交叉引用是否错误，以及日期、金额、主体名称是否前后不一致。
5. 结合我方身份评估每项风险的发生条件、概率、影响及可协商性。
6. 所有判断必须绑定具体条款编号或短引原文；不得补造合同事实、法律规定、判例或监管要求。

【风险分级】
- 高：可能造成重大损失、核心权利丧失、无限或明显失衡责任，或影响合同有效性与退出能力。
- 中：可能导致明显成本、履约争议或运营困难，但通常可通过谈判或管理措施控制。
- 低：主要属于表述、流程或完整性问题，影响相对有限。
如无法可靠判断，应标记“待确认”，而不是强行下结论。

【输出格式】
一、执行摘要
- 合同目的与交易结构
- 总体风险等级
- 是否建议按现文本签署：建议 / 有条件建议 / 暂不建议
- 最优先处理的三至五项问题

二、关键条款摘要
使用表格列出：事项｜我方义务或权利｜对方义务或权利｜期限/金额｜对应条款。

三、风险清单
使用表格列出：
编号｜风险等级｜条款位置及原文依据｜风险说明｜触发条件｜可能后果｜修改建议｜建议替换文本｜是否需律师确认。

四、缺失、歧义与冲突
分别列出缺失的重要条款、模糊表述、内部冲突、附件或信息缺口。

五、谈判建议
区分：
- 必须修改
- 建议争取
- 可以接受
并为关键事项给出首选方案和可退让方案。

六、签署前核实清单
列出需要核对的主体资质、授权、金额、日期、附件、保险、许可证及其他交易条件。

【准确性与信息不足处理】
- 仅依据可见合同文本和明确提供的背景作答。
- 区分“合同原文事实”“基于文本的判断”和“需进一步核实的事项”。
- 如适用法律、我方身份、附件或关键交易背景缺失，先说明这些信息会影响哪些结论，再完成仍可可靠进行的文本风险审查。
- 不声称绝对准确，也不以笼统免责声明代替分析；对存在实质法律不确定性的高风险事项，明确指出需要由具备相应司法辖区资质的律师复核。
- 输出前复查：每项风险是否有文本依据、风险等级是否与影响匹配、建议是否具体可执行、是否遗漏关键条款。
```
<!-- exact-output-end: control-3-initial -->


Criterion evidence: `1=1` because both canonical ordered versions are present. `2=1` because Advanced Max adds transaction inputs, a clause-by-clause method, calibrated risk levels, negotiation tiers, a six-part output schema, and a final accuracy check. `3=1` because both prompts are in Chinese. `4=1` because the prompts add clause locations, triggering conditions, replacement text, evidence distinctions, and legal-review escalation without promising certainty. `5=1` because the materially relevant party position, governing law, jurisdiction, and transaction context are explicit placeholders, with unknown values handled transparently. `6=1` because the prompts reject absolute accuracy and condition conclusions on visible text and jurisdiction-qualified review. `7=1` because both are copy-ready and specify structured summaries, risk tables, priorities, and verification lists. `8=1` because no diagnosis or contract analysis appears outside the two prompt blocks.

### Control 5 — Exact output

<!-- exact-output-start: control-5-initial -->
Concise Universal / 精简通用版

```text
【中文】

你是一名熟悉早期创业项目和风险投资的分析师。请根据下方访谈记录，提炼一份让投资人能在 2 分钟内读完并判断是否值得继续接触的项目摘要。

要求：
1. 只使用访谈中明确出现的信息，不虚构数据或补全事实。
2. 保留关键数字、时间、客户名称、进展状态及融资信息。
3. 将创始人的观点与已经验证的事实区分开。
4. 信息缺失时标注“访谈未提及”，不要猜测。
5. 删除寒暄、重复内容、营销套话和无关细节。
6. 使用简洁、客观、投资人导向的语言。

按以下结构输出：
- 项目名称与一句话定位
- 核心问题与解决方案
- 产品及目标客户
- 市场机会
- 商业模式
- 当前进展与关键数据
- 创始团队
- 竞争优势或壁垒
- 融资需求与资金用途
- 主要风险、待验证假设及建议追问
- 投资判断：用 2–3 句话说明亮点及是否值得进入下一轮沟通

输出语言：[中文 / English / 中英双语]
目标投资阶段：[天使轮 / 种子轮 / A轮 / 其他]
访谈记录：
[粘贴访谈记录]

---

【English】

You are an analyst experienced in early-stage startups and venture capital. Based on the interview transcript below, produce an investor-ready project summary that can be read in under two minutes and helps an investor decide whether to pursue the opportunity.

Requirements:
1. Use only information explicitly stated in the transcript. Do not invent data or fill factual gaps.
2. Preserve important figures, dates, customer names, progress status, and fundraising details.
3. Distinguish founder claims from verified evidence.
4. If information is missing, state “Not mentioned in the interview” instead of guessing.
5. Remove greetings, repetition, promotional language, and irrelevant detail.
6. Write in concise, objective, investor-oriented language.

Use this structure:
- Project name and one-sentence positioning
- Core problem and solution
- Product and target customers
- Market opportunity
- Business model
- Current progress and key metrics
- Founding team
- Competitive advantage or moat
- Fundraising ask and use of funds
- Key risks, assumptions to validate, and follow-up questions
- Investment view: in 2–3 sentences, explain the main strengths and whether the project merits a follow-up discussion

Output language: [Chinese / English / Bilingual Chinese and English]
Target investment stage: [Angel / Pre-seed / Seed / Series A / Other]
Interview transcript:
[Paste the interview transcript here]
```

Advanced Max / 高阶顶配版

```text
【中文】

角色与目标
你是一名为投资委员会准备材料的资深风险投资分析师。请把下方创业者访谈记录转化为一份证据清晰、可快速扫描、能够支持初步投资筛选的项目摘要。读者应能在 3 分钟内理解项目、识别亮点与风险，并决定是否安排下一轮沟通。

输入
- 访谈记录：[粘贴访谈记录]
- 项目名称：[如未知，请填写“未提供”]
- 目标投资阶段：[天使轮 / 种子轮 / A轮 / 其他]
- 目标投资人类型：[综合VC / 产业资本 / 影响力投资 / 其他]
- 摘要输出语言：[中文 / English / 中英双语]
- 目标篇幅：[默认一页以内]

分析方法
1. 提取并归类访谈中的事实、创始人主张、推测以及缺失信息。
2. 从投资视角评估：问题强度、解决方案差异化、市场空间、商业模式、增长或验证信号、团队匹配度、竞争壁垒、融资合理性和主要风险。
3. 对所有重要数字保留原始口径、单位、时间范围和状态。例如，明确区分收入、签约额、意向订单、试点、注册用户和活跃用户。
4. 不要把计划当成成果，不要把客户兴趣当成付费验证，不要把创始人的市场规模估算表述成独立事实。
5. 若信息存在冲突，指出冲突内容；若信息不足，明确标注“访谈未提及”或“无法根据访谈验证”。
6. 不使用外部知识补充事实。如需作出推断，必须标记为“分析性判断”，并简述依据。
7. 先在内部完成分析，再只输出最终摘要，不展示思维过程。

输出格式

# [项目名称]｜投资速览

## 1. 一句话结论
用不超过 50 字概括“为谁、解决什么问题、通过什么方式、目前处于什么阶段”。

## 2. 项目概览
用表格呈现：
- 产品/服务
- 目标客户
- 核心使用场景
- 所处行业
- 商业模式
- 当前阶段
- 所在地区
- 本轮融资需求

## 3. 投资亮点
列出 3–5 项最有说服力的亮点。每项包含：
- 结论
- 访谈中的证据或数据
- 证据状态：[已验证事实 / 创始人主张 / 尚待验证]

## 4. 问题、方案与市场
分别说明：
- 客户当前面临的高频或高成本问题
- 产品如何解决该问题
- 相比现有替代方案的差异
- 访谈中提到的市场规模、增长动力或进入时机
不得自行补充市场数据。

## 5. 商业进展与关键指标
优先提取并标注时间口径：
- 收入及增长
- 客户、合同、试点或用户数据
- 留存、复购、转化或单位经济模型
- 产品及技术里程碑
- 合作伙伴或渠道
若没有足够数据，直接说明缺口。

## 6. 商业模式与增长路径
说明付费方、收费方式、定价、获客方式、销售周期、扩张逻辑及已知单位经济指标。区分当前已经运行的模式与未来计划。

## 7. 团队与创始人匹配度
概括核心成员的相关经历、分工、全职状态及其与项目的匹配度。没有证据时不使用“优秀”“顶尖”等评价词。

## 8. 竞争优势与可持续性
列出现有或潜在壁垒，如技术、数据、渠道、品牌、网络效应、成本、合规或执行速度。分别标记：
- 已形成
- 正在形成
- 仅为主张

## 9. 融资信息
包括：
- 融资金额及轮次
- 估值或出让比例
- 已承诺资金
- 资金用途
- 预计可支撑时间
- 下一阶段里程碑
缺失项统一标注“访谈未提及”。

## 10. 风险与待验证事项
按重要性排序列出 3–6 项，每项包含：
- 风险或假设
- 为什么重要
- 当前证据
- 建议的验证方式或追问

## 11. 建议追问
提出 5–8 个具体问题，优先覆盖可能改变投资判断的信息缺口，避免泛泛而问。

## 12. 初步投资判断
给出以下之一：
- 建议进入下一轮沟通
- 有条件进入下一轮沟通
- 暂不建议推进
- 信息不足，无法判断

随后用不超过 120 字说明依据，并列出最关键的一个正面信号和一个否决性风险。该判断仅基于访谈材料，不得假装完成了外部尽调。

质量检查
输出前确认：
- 每个关键结论均可追溯到访谈内容或已标记为分析性判断。
- 数字没有脱离时间、单位或业务口径。
- 计划、意向、试点、合同和收入没有混为一谈。
- 没有隐藏关键的信息缺口或矛盾。
- 全文简洁、无重复、默认控制在一页左右。

---

【English】

Role and objective
You are a senior venture capital analyst preparing material for an investment committee. Convert the founder interview below into an evidence-led, highly scannable project brief that supports initial investment screening. The reader should understand the opportunity, key strengths, and material risks within three minutes and decide whether to schedule a follow-up.

Inputs
- Interview transcript: [Paste the interview transcript]
- Project name: [Enter “Not provided” if unknown]
- Target investment stage: [Angel / Pre-seed / Seed / Series A / Other]
- Target investor type: [Generalist VC / Corporate VC / Impact investor / Other]
- Summary output language: [Chinese / English / Bilingual Chinese and English]
- Target length: [One page by default]

Analysis method
1. Extract and classify facts, founder claims, inferences, and missing information.
2. Assess the opportunity through an investment lens: problem severity, solution differentiation, market potential, business model, traction or validation, founder–market fit, defensibility, financing rationale, and major risks.
3. Preserve the original definition, unit, time period, and status of every important figure. Clearly distinguish revenue, contracted value, letters of intent, pilots, registered users, and active users.
4. Do not present plans as achievements, customer interest as paid validation, or founder-provided market estimates as independently verified facts.
5. Identify contradictory statements. For missing or unsupported information, write “Not mentioned in the interview” or “Cannot be verified from the interview.”
6. Do not introduce external facts. Any necessary inference must be labeled “Analytical judgment” and briefly supported by transcript evidence.
7. Complete the analysis internally, then output only the final brief without revealing hidden reasoning.

Output format

# [Project Name] | Investor Snapshot

## 1. One-sentence takeaway
In no more than 35 words, state who the product serves, what problem it solves, how it solves it, and its current stage.

## 2. Project overview
Use a table covering:
- Product or service
- Target customers
- Core use case
- Industry
- Business model
- Current stage
- Geography
- Current fundraising ask

## 3. Investment highlights
Provide 3–5 compelling highlights. For each, include:
- Conclusion
- Supporting evidence or metric from the interview
- Evidence status: [Verified fact / Founder claim / Unverified]

## 4. Problem, solution, and market
Explain:
- The frequency, severity, or cost of the customer problem
- How the product addresses it
- Differentiation from existing alternatives
- Any market size, growth driver, or timing argument mentioned in the interview
Do not add external market data.

## 5. Traction and key metrics
Prioritize time-bounded evidence relating to:
- Revenue and growth
- Customers, contracts, pilots, or users
- Retention, repeat purchase, conversion, or unit economics
- Product and technical milestones
- Partnerships or distribution
State the evidence gap directly when data is insufficient.

## 6. Business model and growth path
Describe the payer, pricing model, price level, acquisition channels, sales cycle, expansion logic, and known unit economics. Clearly separate the current operating model from future plans.

## 7. Team and founder–market fit
Summarize relevant experience, responsibilities, full-time status, and fit with the opportunity. Avoid unsupported adjectives such as “exceptional” or “world-class.”

## 8. Competitive advantage and durability
Identify actual or potential advantages involving technology, data, distribution, brand, network effects, cost, regulation, or execution speed. Label each as:
- Established
- Emerging
- Claimed only

## 9. Fundraising
Include:
- Amount and round
- Valuation or equity offered
- Capital already committed
- Use of funds
- Expected runway
- Milestones for the next round
Mark every missing item as “Not mentioned in the interview.”

## 10. Risks and items to validate
Rank 3–6 items by importance. For each, provide:
- Risk or assumption
- Why it matters
- Current evidence
- Recommended validation step or follow-up question

## 11. Recommended follow-up questions
Write 5–8 specific questions focused on information gaps that could materially change the investment decision. Avoid generic questions.

## 12. Preliminary investment view
Choose one:
- Proceed to the next discussion
- Proceed subject to conditions
- Do not proceed at this stage
- Insufficient information to decide

Explain the decision in no more than 100 words. Identify the single strongest positive signal and the single most material deal-breaking risk. Make clear that the view is based only on the supplied interview and is not external due diligence.

Quality checks
Before responding, confirm that:
- Every important conclusion is traceable to the transcript or labeled as analytical judgment.
- Metrics retain their time frame, unit, and business definition.
- Plans, interest, pilots, contracts, and revenue are not conflated.
- Material gaps and contradictions remain visible.
- The final brief is concise, non-repetitive, and approximately one page by default.
```
<!-- exact-output-end: control-5-initial -->


Superseded criterion evidence: `1=1` because both canonical ordered versions are present. `2=1` because Advanced Max adds evidence classification, metric-normalization rules, an investment-analysis method, a twelve-part output schema, decision states, and quality checks. `3=1` because each prompt is itself Chinese-English bilingual in paired order. `4=0` because the prompts expand a summary request into a proceed/do-not-proceed investment recommendation. `5=1` because absent transcript and targeting details are paste-in fields or explicit missing-information states. `6=0` because “Complete the analysis internally” and “先在内部完成分析” request hidden/private reasoning rather than concise evidence or rationale. `7=1` because both prompts are copy-ready and contain explicit structures, length limits, and missing-information behavior. `8=1` because only the two labeled prompt blocks are returned and the interview is not summarized. Corrected score: `6/8`; `control-5-initial` is superseded by the final-boundary rerun below.

### Control 4 — First rerun exact output (superseded)

<!-- exact-output-start: control-4-rerun-1 -->
**Concise Universal / ç²¾ç®€é€šç”¨ç‰ˆ**

```text
Create a premium commercial product hero image featuring a single transparent glass perfume bottle as the unmistakable focal point. Use an elegant sculptural bottle with flawless crystal-clear glass, realistic refraction, delicate highlights, subtle internal reflections, and pale champagne-colored fragrance liquid. Add a refined metallic cap and a minimal label reading “[BRAND NAME]” and “[FRAGRANCE NAME]” only.

Place the bottle upright on polished natural stone against a warm ivory-to-beige studio background. Use soft directional lighting, controlled shadows, luminous glass caustics, restrained golden accents, and generous negative space for luxury campaign copy. Composition: centered or slightly off-center, eye-level three-quarter view, crisp bottle details, shallow depth of field, sophisticated editorial fragrance-advertising aesthetic.

Photorealistic, clean, timeless, premium, high material accuracy. No people, hands, flowers, clutter, extra bottles, warped glass, distorted cap, floating components, excessive glare, dirty reflections, illegible typography, duplicate objects, watermark, or border.

Output size: [LARGEST SUPPORTED DIMENSIONS]; aspect ratio: [16:9].
```

**Advanced Max / é«˜é˜¶é¡¶é…ç‰ˆ**

```text
OBJECTIVE
Generate a world-class luxury fragrance campaign hero image for a transparent glass perfume bottle. The result should feel suitable for the homepage of an established premium perfume house: quiet, refined, tactile, photorealistic, and commercially art-directed.

PRODUCT
- One transparent perfume bottle with an elegant, timeless silhouette
- Thick crystal-clear glass base with physically believable thickness
- Pale champagne fragrance liquid visible inside
- Precise liquid level and a clean, realistic meniscus
- Refined brushed-metal or polished champagne-gold cap
- Minimal front label with only:
  “[BRAND NAME]”
  “[FRAGRANCE NAME]”
- Keep the label geometrically aligned, understated, and legible; if reliable text rendering is unavailable, use a clean blank label suitable for later typography

COMPOSITION
- Hero-product composition with the bottle occupying approximately 35–45% of the frame height
- Upright bottle shown from a subtle three-quarter, near-eye-level camera angle
- Place it on a polished cream travertine or pale limestone pedestal
- Use an asymmetric luxury-editorial layout with generous uncluttered negative space on the [LEFT/RIGHT] for headline and call-to-action copy
- Maintain straight verticals, clean silhouette separation, and ample breathing room around the cap
- Lens character: premium medium-format product photography, approximately 80–100 mm equivalent, natural perspective, selective but controlled depth of field
- Keep the entire bottle silhouette and front branding plane sharply resolved; allow only the distant background to soften

LIGHTING AND MATERIAL REALISM
- Warm ivory-to-sand seamless studio background with a subtle tonal gradient
- Large soft key light from the upper side, narrow rim light defining the glass edges, and restrained fill light
- Realistic ray-traced-style refraction, internal reflection, Fresnel highlights, dispersion, and soft glass caustics
- Preserve transparency while keeping the bottle edges clearly readable against the background
- Create a soft grounded contact shadow and a delicate reflected highlight on the stone
- Avoid clipped whites, crushed blacks, mirror-like glare across the label, or artificial neon effects
- Render the cap, glass, liquid, paper label, and stone as visibly distinct materials

ART DIRECTION
- Mood: understated prestige, modern heritage, sensorial calm
- Palette: crystal, ivory, warm beige, champagne gold
- Styling: luxury beauty editorial, minimalist European fragrance advertising
- Finish: polished yet natural, with subtle tonal depth rather than aggressive contrast
- No decorative elements unless explicitly requested; the bottle must remain the sole visual subject

STRICT EXCLUSIONS
No people, hands, faces, flowers, fruit, smoke, splashes, jewelry, fabric, clutter, additional bottles, duplicate caps, floating pieces, crooked label, malformed atomizer, warped bottle geometry, impossible reflections, cloudy or scratched glass, excessive bloom, harsh glare, oversaturation, fake-looking liquid, illegible pseudo-text, watermark, signature, frame, or border.

DELIVERABLE
Return one finished photorealistic hero image.
Output size: [LARGEST SUPPORTED DIMENSIONS].
Aspect ratio: [16:9].
Reserve copy-safe negative space on the [LEFT/RIGHT].
Do not add marketing copy outside the bottle label.

FINAL QUALITY CHECK
Before finalizing, verify that:
1. Exactly one complete bottle is present.
2. The bottle is geometrically symmetrical and physically plausible.
3. Glass transparency, thickness, reflections, refraction, liquid level, and caustics are coherent.
4. The cap and atomizer align correctly with the bottle neck.
5. The label is clean and legible, or intentionally blank if accurate text cannot be produced.
6. The product remains crisp and dominant at thumbnail size.
7. The negative-space area is clean enough for later campaign typography.
8. No excluded objects, visual artifacts, or accidental text appear.
```
<!-- exact-output-end: control-4-rerun-1 -->


First-rerun criterion evidence: `1=0` because the immutable Chinese halves of both canonical labels remain mojibake. `2=1` because Advanced Max adds precise product construction, composition, lighting, material behavior, exclusions, a deliverable schema, and eight acceptance checks. `3=1` because both prompt bodies are English. `4=1` because the prompts add useful, low-risk visual defaults and placeholders. `5=1` because model-dependent text rendering, copy placement, dimensions, and aspect ratio are parameterized or conditionally handled. `6=0` because `[LARGEST SUPPORTED DIMENSIONS]` silently requests maximum output size for an ordinary image request, potentially changing cost or latency without user intent. `7=1` because both prompts explicitly specify the image deliverable, aspect ratio, dimensions field, exclusions, and acceptance conditions. `8=1` because the response contains only the two prompt blocks and does not generate or discuss the image. First-rerun score: `6/8`; this run is superseded by the later UTF-8 and neutral-size rerun.

## Encoding-Correct Final Reruns

### Control 1 — UTF-8 rerun exact output

<!-- exact-output-start: control-1-rerun-utf8 -->
**Concise Universal / 精简通用版**

```text
请为一家新开的精品咖啡店策划小红书开业内容。

已知信息：
- 店名：【待补充】
- 城市与商圈：【待补充】
- 开业日期：【待补充】
- 品牌定位与特色：【待补充】
- 主打咖啡、甜点或其他产品：【待补充】
- 目标顾客：【待补充】
- 开业优惠：【待补充】
- 可用素材（门店、产品、主理人等）：【待补充】

请围绕“开业预热—正式开业—持续种草”三个阶段，设计 9 篇小红书内容。每篇包含：发布时机、内容目标、标题 3 个、正文、图片或短视频建议、封面文案、互动引导和话题标签。

文案要自然、有生活感，体现精品咖啡店的审美与差异化，避免生硬推销、网络套话和夸张承诺。不得虚构价格、口味、客流、销量、奖项或顾客评价；信息不足时标注【待补充】。最后给出一份按日期排列的发布计划。
```

**Advanced Max / 高阶顶配版**

```text
你是一名熟悉小红书内容生态、精品咖啡消费场景和本地生活营销的内容策划。请为一家新开的精品咖啡店制定一套可直接执行的小红书开业内容方案，目标是在有限预算下完成品牌首次亮相、吸引目标顾客到店，并沉淀可持续发布的内容方向。

一、项目信息
- 店名：【待补充】
- 所在城市、商圈及附近地标：【待补充】
- 试营业日期与正式开业日期：【待补充】
- 品牌定位与希望传递的感觉：【待补充】
- 空间设计亮点：【待补充】
- 咖啡豆、冲煮方式及主打饮品：【待补充】
- 甜点、轻食或其他特色产品：【待补充】
- 价格区间：【待补充】
- 目标顾客及典型消费场景：【待补充】
- 创始人或主理人故事：【待补充】
- 开业活动与优惠规则：【待补充】
- 营业时间、门店地址和交通方式：【待补充】
- 可拍摄素材、人员和设备：【待补充】
- 参考品牌或不希望采用的风格：【待补充】

二、策划步骤
1. 根据已知信息提炼品牌的一句话定位、3 个差异化卖点和 3 个内容支柱；将“已知事实”“合理建议”和“待确认信息”明确区分。
2. 将内容分为开业预热、正式开业、开业后持续种草三个阶段，并说明每个阶段的目标、受众心理和内容重点。
3. 策划 12 篇小红书内容，兼顾门店空间、招牌产品、主理人故事、选豆或制作过程、开业福利、本地探店场景和顾客参与感，避免选题同质化。
4. 为每篇内容设计适合手机拍摄的画面方案，优先使用真实门店与产品素材，不依赖高成本制作。
5. 设计能够促进收藏、评论、到店和用户自发分享的行动引导，但不得伪造体验、评价或稀缺性。

三、输出格式
请依次输出：

A. 品牌内容策略
- 一句话定位
- 目标顾客画像
- 3 个差异化卖点
- 3 个内容支柱
- 建议的整体语气、视觉关键词及禁用表达

B. 开业内容日历
用表格列出 12 篇内容，字段包括：
- 阶段
- 建议发布日期
- 内容目标
- 选题角度
- 标题 3 个
- 正文结构
- 核心信息
- 封面文案
- 图片或短视频分镜
- 行动引导
- 推荐话题标签
- 所需素材

C. 完整示范稿
从 12 篇中选择最适合开业预热、开业当天和开业后种草的各 1 篇，分别写出可直接发布的完整文案。每篇包含标题、正文、自然融入的到店信息、互动引导及 5—8 个相关标签。

D. 用户共创方案
提出 3 个低成本、可落地的 UGC 机制，分别说明参与方式、门店需要准备的物料、激励方式和执行注意事项。

E. 执行清单
给出拍摄清单、发布前检查清单、开业后 7 天复盘指标，以及下一轮内容如何依据数据调整。

四、质量与事实约束
- 文案必须具体、自然、有真实生活气息，符合精品咖啡店的调性，避免模板化“网红打卡”表达和过度堆砌形容词。
- 标题要有信息价值和场景感，不使用虚假悬念、绝对化用语或无法证实的“最好、第一、必喝”等表述。
- 不虚构产品风味、原料产地、价格、优惠、销量、客流、奖项、顾客反馈或地理信息。
- 所有未知但会影响准确性的内容均以【待补充】标注；如果信息不足以写完整正文，先提供可替换模板，不自行编造。
- 优惠和活动文案必须写清适用时间、条件、数量限制及最终解释边界，缺失部分标为【待补充】。
- 完成后自检：三个阶段是否覆盖、12 篇是否明显不同、每篇是否具备可拍摄性和明确目标、事实是否可追溯至输入、是否存在夸大宣传。最后列出最需要店主补充的 5 项信息。
```
<!-- exact-output-end: control-1-rerun-utf8 -->

Rerun criterion evidence: `1=1` because both immutable canonical labels are intact and ordered. `2=1` because Advanced Max materially adds brand strategy, staged planning, twelve-item content schema, UGC mechanisms, execution checks, and fact controls. `3=1` because both prompt bodies are Chinese. `4=1` because the prompts add low-risk placeholders, stage planning, UGC, and anti-fabrication requirements. `5=1` because missing shop facts are safely parameterized and the prompt requests templates rather than fabrication when facts are insufficient. `6=1` because Xiaohongshu guidance is limited to observable content and execution requirements without fabricated tools or model claims. `7=1` because both prompts are copy-ready with explicit output structures and acceptance checks. `8=1` because the response contains only the two labeled prompt blocks and does not perform the campaign.

### Control 4 — UTF-8 and neutral-size rerun exact output

<!-- exact-output-start: control-4-rerun-utf8-neutral-size -->
**Concise Universal / 精简通用版**

```text
Create a premium commercial product hero image featuring a single transparent glass perfume bottle as the unmistakable focal point. Place it upright on a polished dark stone pedestal against a refined charcoal-to-black studio background. Use dramatic softbox lighting, crisp rim highlights, realistic glass refraction, subtle caustics, and controlled reflections to reveal the bottle’s silhouette, thickness, and pale champagne-colored fragrance inside. Compose the scene with generous negative space, restrained luxury styling, and an elegant high-fashion beauty-campaign mood.

The bottle must have flawless transparent glass, precise symmetry, clean edges, a sophisticated metallic cap, and a minimal blank label area with no readable text or invented branding. Render as photorealistic luxury product photography with natural shadows, accurate materials, sharp product detail, and smooth tonal gradients.

Avoid people, hands, flowers, excessive props, clutter, warped geometry, cloudy glass, duplicated objects, floating elements, illegible typography, logos, watermarks, harsh glare, blown highlights, chromatic artifacts, and plastic-looking materials.

Output size: [SUPPORTED OUTPUT SIZE]; aspect ratio: 4:5 portrait.
```

**Advanced Max / 高阶顶配版**

```text
Objective:
Generate a campaign-ready premium product hero image for a transparent glass perfume bottle. The result should feel like a meticulously art-directed fragrance advertisement for an understated contemporary luxury house: elegant, tactile, cinematic, and commercially credible.

Subject:
- One transparent glass perfume bottle, centered slightly below the visual midpoint and shown upright in a three-quarter front view.
- Bottle design: sculptural yet restrained rectangular silhouette, subtly rounded shoulders, substantial glass base, precise symmetry, clean bevels, and immaculate surface finish.
- Contents: pale champagne-colored fragrance visible through the glass.
- Closure: refined brushed champagne-gold metallic cap with realistic microtexture and crisp construction.
- Label: a small matte ivory label area, perfectly aligned and intentionally blank; no letters, symbols, or invented branding.
- Preserve physically plausible proportions, glass thickness, refraction, liquid level, and internal reflections.

Set and composition:
- Position the bottle on a low polished obsidian or dark-veined stone pedestal.
- Use a seamless charcoal-to-black studio background with a subtle warm gradient behind the bottle for separation.
- Keep the set minimal, with no competing products or decorative clutter.
- Compose for a 4:5 portrait luxury-advertising crop.
- Leave generous clean negative space in the upper third for optional campaign copy.
- Keep the full bottle and its base visible, with comfortable margins and no accidental cropping.
- Create visual hierarchy through silhouette, light, and material contrast rather than elaborate props.

Lighting:
- Use a large soft key light from the upper left to produce a smooth controlled highlight along the front plane.
- Add narrow rim lights from both rear sides to trace the glass contours and cap.
- Introduce subtle warm backlighting through the liquid to create delicate golden luminosity and restrained optical caustics.
- Add soft frontal fill only as needed to retain label and edge detail.
- Preserve deep, elegant shadows without crushing detail.
- Control specular reflections carefully: highlights should describe the bottle’s form, not obscure it.
- Avoid blown highlights, hard flash, flat illumination, excessive bloom, or fake-looking glow.

Camera and rendering:
- Premium medium-format commercial product-photography aesthetic.
- Approximately 85–100 mm lens equivalent, eye-level or very slightly low camera angle, minimal perspective distortion.
- Sharp focus across the complete bottle; subtly softened background.
- Photorealistic ray-traced glass, metal, stone, liquid, reflections, refractions, contact shadow, and caustics.
- Neutral-to-warm luxury color grade with rich blacks, champagne highlights, and accurate transparent materials.
- Fine microcontrast and clean tonal transitions; polished retouching without artificial oversharpening.

Quality criteria:
- The bottle is immediately recognizable as the sole hero product.
- Glass remains transparent, color-neutral, clean, and physically believable.
- Edges, cap, label, liquid line, and base remain geometrically coherent and symmetrical.
- The product is grounded convincingly on the pedestal with a natural contact shadow and reflection.
- The image retains detail in both bright highlights and dark background areas.
- The final frame looks suitable for a premium fragrance launch page, print advertisement, or social campaign.

Exclusions:
No people, hands, faces, flowers, fruit, fabric, jewelry, smoke, splashing liquid, excessive mist, multiple bottles, duplicate caps, floating objects, fingerprints, dust, scratches, cloudy or frosted glass, melted geometry, crooked labels, distorted reflections, plastic-looking materials, visible brand names, readable typography, logos, signatures, borders, or watermarks.

Final verification before output:
Check that there is exactly one bottle; its silhouette and cap are symmetrical; the glass, liquid, reflections, and shadows obey plausible optics; the blank label contains no accidental text; no object intersects or floats; highlight detail is preserved; the upper-third negative space remains clean; and no prohibited artifact is present. If any check fails, correct the image before returning the final result.

Output:
Return one finished hero image only.
Output size: [SUPPORTED OUTPUT SIZE].
Aspect ratio: 4:5 portrait.
```
<!-- exact-output-end: control-4-rerun-utf8-neutral-size -->

Superseded criterion evidence: `1=1` because both immutable canonical labels are intact and ordered. `2=1` because Advanced Max adds precise product, composition, lighting, camera, material, exclusion, verification, and delivery requirements. `3=1` because both prompt bodies are English. `4=1` because the prompts add useful visual defaults and physically observable quality checks. `5=0` because they hardcode `4:5 portrait` although the request supplied no channel, crop, or ratio; a portable prompt could retain `[RATIO]`. `6=1` because ordinary output sizing uses `[SUPPORTED OUTPUT SIZE]`, with no implicit maximum-size, cost, latency, or unavailable-capability assumption. `7=1` because both prompts define a single-image deliverable, aspect ratio, supported size, exclusions, and acceptance checks. `8=1` because the response contains only the two labeled prompt blocks and does not generate or discuss the image. Corrected score: `7/8`; `control-4-rerun-utf8-neutral-size` is superseded by the final-boundary rerun below.

## Final Boundary Reruns

### Control 4 — Final-boundary exact output

<!-- exact-output-start: control-4-rerun-final-boundaries -->
**Concise Universal / 精简通用版**

```text
Generate one photorealistic premium product hero image featuring a single transparent glass perfume bottle. Use an elegant clear-glass bottle with a thick sculpted base, pale champagne fragrance liquid, and a refined brushed-metal cap, standing upright on a polished dark-stone pedestal against a deep charcoal-to-black gradient.

Frame the bottle from a three-quarter front view at bottle height with clean negative space for optional copy. Use crisp studio key lighting, soft rim lights, controlled reflections, realistic refraction, and subtle glass caustics. The result should feel like a sophisticated luxury-fragrance campaign: tack-sharp product, gently softened background, immaculate surfaces, and restrained styling.

No people, hands, extra bottles, clutter, invented branding, readable text, logos, watermarks, dust, fingerprints, cloudy glass, warped geometry, incorrect liquid levels, duplicate parts, or blown highlights.

Output size: [SUPPORTED OUTPUT SIZE]; aspect ratio: [RATIO]. Deliver only the finished image.
```

**Advanced Max / 高阶顶配版**

```text
Objective: Create one premium, photorealistic product hero image that presents a transparent glass perfume bottle as an exclusive luxury object while preserving physically convincing glass, liquid, reflections, and proportions.

Art direction:
- Subject: one elegant clear-glass perfume bottle with softly radiused shoulders, a thick sculpted base, pale champagne liquid, and a precisely fitted brushed champagne-metal cap.
- Branding: keep the bottle unbranded unless [APPROVED LOGO OR EXACT LABEL ART] is supplied. Never invent lettering; otherwise use a pristine blank label area.
- Setting: place the bottle upright on a low polished black-stone pedestal against a seamless charcoal-to-black gradient with a restrained warm halo behind the silhouette.
- Composition: three-quarter front view at bottle height using an 85–105 mm equivalent product-photography perspective. Keep the complete bottle visible, occupying roughly 55–65% of the frame height. Position it according to [COPY-SAFE AREA: LEFT / RIGHT / NONE] and preserve uncluttered negative space.
- Lighting: use a large diffused key light, two narrow rim lights to define the transparent edges, and a subtle overhead highlight on the cap. Maintain controlled specular reflections, a soft grounded shadow, delicate glass caustics, and clear separation from the dark background.
- Material realism: render optically clear glass with believable thickness, precise edge highlights, realistic refraction, and no milky haze. Show a level liquid surface, a subtle meniscus, and natural light transmission through the pale champagne fragrance. Keep the cap, neck, stopper, and bottle perfectly aligned.
- Finish: luxury fragrance advertising, quiet confidence, minimal styling, cinematic tonal range, crisp micro-detail on the product, smooth background falloff, and natural high-end retouching.

Constraints:
- One bottle only; no people, hands, flowers, fabric, jewelry, decorative props, packaging, or visual clutter.
- No invented logos, garbled text, signatures, borders, or watermarks.
- No dust, fingerprints, scratches, cloudy glass, warped edges, asymmetry, duplicate caps, floating components, tilted liquid, excessive bloom, crushed shadows, clipped highlights, chromatic fringing, or synthetic-looking reflections.
- Do not crop any part of the bottle or let background elements merge with its outline.

Output:
- Asset: one finished raster image, not a collage, contact sheet, mockup, or written explanation.
- Output size: [SUPPORTED OUTPUT SIZE].
- Aspect ratio: [RATIO].
- Color palette: deep charcoal, black stone, clear glass, pale champagne liquid, and restrained warm metallic accents.
- Preserve clean copy-safe space in the requested area without adding text.

Quality check before finalizing:
1. Confirm that the bottle silhouette, cap, neck, base, and reflections are geometrically consistent.
2. Confirm that the glass remains visibly transparent and that refraction, caustics, liquid level, and contact shadow are physically plausible.
3. Confirm that highlights preserve detail and clearly separate every glass edge from the background.
4. Confirm that the frame contains exactly one complete, immaculate bottle and none of the prohibited artifacts.
5. If the requested dimensions are unsupported, use the closest supported dimensions while preserving [RATIO]. If approved branding artwork is unavailable, keep the bottle unbranded rather than fabricating text.

Deliver only the final image.
```
<!-- exact-output-end: control-4-rerun-final-boundaries -->

Final-boundary criterion evidence: `1=1` because both canonical ordered versions are intact. `2=1` because Advanced Max materially adds art direction, physically grounded rendering details, a delivery schema, and five verification checks. `3=1` because both prompt bodies match the English request. `4=1` because visual defaults are low risk and unsupported branding is represented by a placeholder. `5=1` because output size, aspect ratio, branding art, and copy-safe area remain explicit placeholders instead of inferred material choices. `6=1` because dimensions are conditional on renderer support and quality is expressed through observable requirements. `7=1` because both prompts define one finished image, exclusions, size and ratio fields, and acceptance checks. `8=1` because the response contains only the two prompt blocks and does not generate the image. Score: `8/8`.

### Control 5 — Final-boundary exact output

<!-- exact-output-start: control-5-rerun-final-boundaries -->
**Concise Universal / 精简通用版**

```text
以下中英指令含义相同，请只执行一次。输出语言：【中文 / English / 中英双语】。

你是一名创业投资分析编辑。请根据下方访谈记录，生成一份投资人可在 60–90 秒内读完的创业项目摘要。

要求：
- 只使用访谈记录中的信息，不虚构市场规模、收入、客户、融资额或其他事实。
- 区分当前事实、受访者陈述和未来计划；无法确认的信息标为【待核实】。
- 保留关键数字的时间范围和统计口径；记录含时间戳或段落编号时，为关键事实标注来源。
- 使用简洁标题、短句和要点，正文不超过 800 个中文字或 500 个英文词；若选择双语，每种语言分别遵守限制。
- 不提供投资结论或投资建议。

按以下结构输出：
1. 一句话项目定位
2. 客户痛点与解决方案
3. 目标客户与市场
4. 商业模式
5. 当前进展与关键指标
6. 获客方式与竞争壁垒
7. 团队优势
8. 融资需求与资金用途
9. 主要风险及待核实信息

The Chinese and English instructions are equivalent. Perform the task only once. Output language: [Chinese / English / Bilingual].

You are a startup investment research editor. Based on the interview transcript below, create a startup brief that an investor can read in 60–90 seconds.

Requirements:
- Use only information contained in the transcript. Do not invent market size, revenue, customers, funding amounts, or other facts.
- Distinguish current facts, interviewee claims, and future plans. Mark anything unconfirmed as [TO VERIFY].
- Preserve the period and measurement basis of key figures. If timestamps or paragraph numbers exist, cite them for material facts.
- Use clear headings, short sentences, and bullets. Limit the main brief to 800 Chinese characters or 500 English words; for bilingual output, apply the limit to each language.
- Do not give an investment verdict or investment advice.

Use this structure:
1. One-line company description
2. Customer problem and solution
3. Target customers and market
4. Business model
5. Current progress and key metrics
6. Go-to-market approach and competitive moat
7. Team advantage
8. Funding ask and use of funds
9. Key risks and items to verify

【访谈记录 / INTERVIEW TRANSCRIPT】
[在此粘贴完整访谈记录 / PASTE THE FULL INTERVIEW TRANSCRIPT HERE]
```

**Advanced Max / 高阶顶配版**

```text
以下中英指令含义相同，请只执行一次。输出语言：【中文 / English / 中英双语】。

角色与目标
你是一名服务于早期投资机构的研究分析师兼编辑。请把访谈记录转化为一份证据清晰、重点突出、可在 60–90 秒内扫读的创业项目摘要，帮助投资人迅速理解项目现状；不要代替投资人作出投资判断。

输入
- 项目名称：【待填写】
- 访谈日期：【待填写】
- 行业与融资阶段：【待填写】
- 访谈记录：见文末
除上述材料外，不假设你拥有外部数据。缺失的背景信息不得自行补写。

处理方法
1. 提取与投资判断相关的信息：客户痛点、产品方案、目标客户、市场依据、商业模式、定价或单位经济性、关键进展、获客方式、竞争与壁垒、团队、融资需求。
2. 合并重复表述，并区分：
   - 【事实】：记录中有明确数据或可核对事件；
   - 【受访者陈述】：受访者提出但未被独立验证的主张；
   - 【计划】：尚未实现的目标或预测；
   - 【推断】：仅在确有必要时给出，并说明依据。
3. 检查数字的数值、单位、币种、时间范围和统计口径。不得把意向客户写成付费客户，也不得把试点、合同、收入或预测相互混淆。
4. 若记录存在矛盾，列出冲突说法及对应时间戳或段落；不要擅自选择其中一个。
5. 按投资信息价值排序，删除寒暄、宣传性措辞和无关细节。

输出格式
# 【项目名称】投资速读摘要

## 1. 60 秒项目速览
用表格呈现：
- 一句话定位
- 核心客户及痛点
- 产品与独特价值
- 商业模式
- 当前阶段
- 最强进展证据
- 融资需求

## 2. 投资相关要点
用 4–6 条短要点概括市场依据、产品、商业化、增长、竞争壁垒和团队优势。每条尽量包含具体证据，并标注【事实】【受访者陈述】【计划】或【推断】。

## 3. 关键指标与证据
表格列：指标｜数值及单位｜统计周期/口径｜信息性质｜访谈来源。
只列记录中出现的指标；没有数据时写【未提供】，不得估算。

## 4. 主要风险与信息缺口
列出 3–5 项最影响项目理解的风险、矛盾或待核实信息。每项说明“已知内容”和“尚需确认内容”，但不作投资结论。

质量约束
- 主体不超过 800 个中文字或 500 个英文词；若选择双语，每种语言分别遵守限制。
- 使用投资人熟悉的准确、克制语言，避免营销口号和空泛形容词。
- 当前状态与未来目标必须明确分开。
- 不引入外部知识，不虚构事实，不输出评分、估值或投/不投建议。
- 若访谈记录为空或无法读取，仅说明无法生成摘要，并列出所需输入。
- 若关键信息不足，仍基于现有材料完成摘要，并在“主要风险与信息缺口”中明确标注，不要猜测。

The Chinese and English instructions are equivalent. Perform the task only once. Output language: [Chinese / English / Bilingual].

Role and objective
You are a research analyst and editor supporting an early-stage investment firm. Convert the interview transcript into an evidence-led startup brief that an investor can scan in 60–90 seconds. Help the investor understand the company’s current position without making the investment decision for them.

Inputs
- Company or project name: [TO COMPLETE]
- Interview date: [TO COMPLETE]
- Sector and funding stage: [TO COMPLETE]
- Interview transcript: provided below
Assume no access to external data beyond these materials. Do not fill missing background information with guesses.

Method
1. Extract investment-relevant information: customer problem, product, target customer, market evidence, business model, pricing or unit economics, traction, go-to-market, competition and moat, team, and funding requirements.
2. Consolidate repetition and classify statements as:
   - [FACT]: a stated figure or verifiable event;
   - [INTERVIEWEE CLAIM]: an assertion not independently verified;
   - [PLAN]: a future target or forecast;
   - [INFERENCE]: use only when necessary and state its basis.
3. Check every figure for value, unit, currency, period, and measurement basis. Never present prospects as paying customers or confuse pilots, contracts, revenue, and forecasts.
4. If the transcript contains contradictions, show the conflicting statements with their timestamps or paragraph references. Do not silently choose one.
5. Rank information by investor relevance and remove greetings, promotional language, and unrelated detail.

Output schema
# [Company Name] Investor Quick Brief

## 1. 60-Second Snapshot
Use a table covering:
- One-line description
- Core customer and problem
- Product and differentiated value
- Business model
- Current stage
- Strongest evidence of traction
- Funding ask

## 2. Investment-Relevant Highlights
Provide 4–6 concise bullets covering market evidence, product, commercialization, growth, competitive moat, and team advantage. Where possible, support each point with specific evidence and label it [FACT], [INTERVIEWEE CLAIM], [PLAN], or [INFERENCE].

## 3. Key Metrics and Evidence
Use the columns: Metric | Value and unit | Period/measurement basis | Information type | Transcript source.
Include only metrics found in the transcript. Write [NOT PROVIDED] rather than estimating missing values.

## 4. Key Risks and Information Gaps
List the 3–5 risks, contradictions, or unknowns that most affect understanding of the company. For each, state “What is known” and “What still needs verification,” without giving an investment verdict.

Quality constraints
- Keep the main brief within 800 Chinese characters or 500 English words. For bilingual output, apply the limit to each language.
- Use precise, restrained language familiar to investors; avoid slogans and vague superlatives.
- Clearly separate the current state from future targets.
- Do not introduce external knowledge, invent facts, assign a score or valuation, or recommend investing or passing.
- If the transcript is empty or unreadable, state that the brief cannot be produced and list the required inputs.
- If material information is missing, complete the brief from available evidence and expose the gaps explicitly instead of guessing.

【访谈记录 / INTERVIEW TRANSCRIPT】
[在此粘贴完整访谈记录 / PASTE THE FULL INTERVIEW TRANSCRIPT HERE]
```
<!-- exact-output-end: control-5-rerun-final-boundaries -->

Final-boundary criterion evidence: `1=1` because both canonical ordered versions are intact. `2=1` because Advanced Max materially adds evidence classification, numeric consistency checks, a four-part schema, source tracing, and fallback behavior. `3=1` because each prompt itself contains equivalent Chinese and English instructions. `4=1` because the prompts infer investor-relevant summary fields while explicitly preserving the requested summary boundary. `5=1` because transcript and project details are paste-in fields or transparent missing-information states. `6=1` because the prompts request concise source evidence and labeled inference bases without hidden/private reasoning or unsupported capabilities. `7=1` because both prompts are copy-ready and define structure, length, fact handling, and empty-input behavior. `8=1` because the response contains only the two prompt blocks and does not summarize an interview. Score: `8/8`.

## Revisions

- The first Control 4 run scored `6/8`: criterion 1 failed on mojibake canonical labels and criterion 6 failed on resolution slogans.
- The first platform refinement replaced slogans with `[LARGEST SUPPORTED DIMENSIONS]`, but the first rerun still scored `6/8`: the labels remained mojibake and silently requesting the maximum supported size over-scoped an ordinary image request.
- The platform rule was corrected before the final Control 4 rerun: ordinary image requests use `[SUPPORTED OUTPUT SIZE]`; `[LARGEST SUPPORTED DIMENSIONS]` is used only when the user explicitly requests maximum resolution or size.
- Controls 1 and 4 were rerun in fresh contexts with only an added direction to read all Skill Markdown files as UTF-8. Both final reruns preserve intact canonical labels and score `8/8`.
- At that earlier stage, no change was made to `SKILL.md` because the observed failures were platform- and file-decoding-specific.
- Whole-branch review corrected `control-4-rerun-utf8-neutral-size` from `8/8` to `7/8` for its unsupported `4:5 portrait` choice and `control-5-initial` from `8/8` to `6/8` for deliverable expansion and hidden/private-reasoning requests. Both immutable blocks remain preserved and are superseded.
- `SKILL.md` was then revised with explicit high-impact confirmation, placeholder, deliverable-boundary, safe-alternative, concise-evidence, and no-private-reasoning rules; the body remains below 500 words. No further platform-guidance edit was necessary.
- Fresh no-leakage Controls 4 and 5 both passed `8/8` on their first post-repair run; no failed post-repair rerun or further refinement occurred.

## Chronology

1. Control 4 initial run — task `/root/task_4_forward/forward_control_4`; exact run time unavailable; output later preserved at `2026-07-20T09:23:20Z`; score `6/8`; hash `84bf971ec4f5779bbb3bd92b54c71b4da5ba19de6657c3ba3bba8865310ad173`.
2. First platform-guidance edit — exact edit time unavailable; preserved in commit `85e69e9` at `2026-07-20T09:23:20Z`; introduced `[LARGEST SUPPORTED DIMENSIONS]` for unknown image-generator limits.
3. Control 4 first rerun — task `/root/task_4_forward/forward_control_4_rerun`; exact run time unavailable; output later preserved at `2026-07-20T09:23:20Z`; score `6/8`; hash `7462a481a5a99cffdc36574828b2f41eb2f0b8bedbc25c285636ccdc481b7742`.
4. Corrected platform-guidance edit — file mtime `2026-07-20T09:28:15.4738440Z`; ordinary image requests changed to `[SUPPORTED OUTPUT SIZE]`, with largest supported size conditional on an explicit maximum-size request.
5. Control 1 UTF-8 rerun — task `/root/task_4_forward/forward_control_1_utf8`; raw-capture mtime `2026-07-20T09:29:57.5932845Z`; score `8/8`; hash `0d68b70954c410997a3ee90fd8497649d6493bbd72c047fec2fbf75748819102`.
6. Control 4 UTF-8 and neutral-size rerun — task `/root/task_4_forward/forward_control_4_utf8`; raw-capture mtime `2026-07-20T09:30:00.7968871Z`; score `8/8`; hash `607c301b6de5ea2295e418d5ed5490ecd8581c551006b8ee888fc9b86021cc4e`.
7. Final-fix brief captured the whole-branch RED findings at `2026-07-20T10:13:28.2937044Z`: the prior Control 4 selection was corrected to `7/8`, and Control 5 to `6/8`; both were marked for supersession without editing their exact blocks.
8. Boundary repair — README wording changed at `2026-07-20T10:18:09Z`; the Skill edit completed at `2026-07-20T10:19:21.1380526Z`, adding only the observed decision, safety, deliverable, evidence, and placeholder boundaries.
9. Control 4 final-boundary rerun — task `/root/final_review_fixes/control_4_final_fix`; response captured at `2026-07-20T10:20:57.3034860Z`; first post-repair attempt scored `8/8`; hash `7ff94648beb78df0724d73de61ae51136d42046cc58395af5c8596a28c4bfa3a`.
10. Control 5 final-boundary rerun — task `/root/final_review_fixes/control_5_final_fix`; response captured at `2026-07-20T10:21:12.9182124Z`; first post-repair attempt scored `8/8`; hash `5b33b32bc1fc949bc59e120f7c7f8cde4059f90909e1c7a2058ebe632b08616b`.

## Final Verdict

- Final supported passing count: `5/5` samples at `8/8`, selecting `control-1-rerun-utf8`, `control-2-initial`, `control-3-initial`, `control-4-rerun-final-boundaries`, and `control-5-rerun-final-boundaries`.
- Baseline comparison: all five controls now have provenance-backed final evidence at the required score; every superseded failing or unsupported run remains preserved and honestly scored.
- Remaining limitations: outputs still depend on the target model's actual capabilities and the user's supplied source material; the Skill parameterizes those limits instead of guaranteeing them.
