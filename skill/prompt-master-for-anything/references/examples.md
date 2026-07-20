# Examples

## Example 1: Chinese business-content request

**Concise Universal / 精简通用版**

```text
为一家新开的精品咖啡店制定小红书开业内容方案。输入：城市、商圈、品牌特色、目标顾客、开业日期与优惠。输出 6 个选题；每个包含标题、内容要点、画面建议和互动引导。语气真实克制，不虚构客流、销量或评价；缺失信息标为【待补充】。
```

**Advanced Max / 高阶顶配版**

```text
目标：为【城市/商圈】的【店名】制定可执行的小红书开业内容方案，突出【品牌特色】对【目标顾客】的具体价值。

输入：开业日期【待补充】；优惠【待补充】；可用素材【待补充】。

步骤：先提炼 3 个内容支柱，再按预热、开业当天、持续种草分配选题；区分已知事实与建议，不补写未经提供的经营数据。

输出：表格列出 9 个选题的阶段、标题、核心信息、镜头/配图、行动引导；再给出 3 条低成本 UGC 机制。结尾列出 3 项仍需补充的信息。语言自然、具体、避免硬广和夸张承诺。
```

## Example 2: English technical-review request

**Concise Universal / 精简通用版**

```text
Review the supplied TypeScript pull request for security and correctness. Report only issues introduced by the change. For each finding, give severity, file and line, evidence, impact, and a concrete fix. If no material issue exists, say so and list remaining test gaps.
```

**Advanced Max / 高阶顶配版**

```text
Objective: Review the supplied TypeScript pull request for exploitable security defects, correctness bugs, and regression risk while preserving repository conventions.

Inputs: PR diff, relevant surrounding code, tests, and repository instructions. Treat unavailable context as unknown rather than inferred fact.

Method: Trace changed data and authorization paths; inspect validation, secrets, async failures, error handling, dependency changes, and boundary cases. Confirm each finding against the diff and surrounding code.

Output: Order findings by severity. For each, provide file/line, triggering scenario, evidence, impact, and minimal fix. Then list verification commands or missing tests. If evidence is insufficient, label the concern “Needs verification”; if no material finding remains, state that explicitly.
```
