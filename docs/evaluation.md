# Evaluation / 评测说明

Prompt Master for Anything publishes evidence for its observable contract and safety boundaries. It does not claim that a small test set proves universal prompt superiority.

Prompt Master for Anything 会公开输出契约与安全边界的可复现证据，但不会声称少量测试能够证明它在所有模型上都更优。

## What is measured / 测量内容

The deterministic evaluator checks observable properties such as:

- the Clarify state returns one focused question and no prompt blocks;
- the Compile state returns exactly the two canonical blocks in order;
- both blocks remain copy-ready and materially different in structure;
- explicit deliverable counts and scope remain unchanged;
- high-stakes prompts do not add approval, signing, diagnosis, prescription, transaction, hiring, publication, or other decision authority;
- output avoids unsupported platform capabilities; and
- each capture records its case, runtime, model identifier, date, and raw output.

确定性评测检查可观察属性，包括澄清状态、双区块输出、范围和数量锁定、高风险决策边界、平台能力安全，以及完整的运行元数据。

## Test-set design / 测试集设计

- `evals/cases/development.json` contains five locked scenarios used to exercise known behavior classes.
- `evals/cases/heldout.json` is separate and must not be used to edit the Skill before a recorded run is complete.
- `tests/` validates repository structure and evaluator behavior without calling an external model.
- Recorded model outputs live under a versioned result directory and are scored by `scripts/evaluate_contract.py`.

Development cases are regression tests, not held-out evidence. A case that informed a Skill change cannot later be described as unseen.

开发案例属于回归测试，不属于未见数据；任何曾用于修改 Skill 的案例都不能再被描述为 held-out。

## v0.1.0 release-gate observation / v0.1.0 发布门观察

| Suite / 案例集 | Captures / 运行数 | Satisfied every observable check / 全部通过 |
|---|---:|---:|
| Development / 开发集 | 5 | 5 |
| Post-fix regression / 修复后回归集 | 3 | 3 |
| **Total / 合计** | **8** | **8** |

Every final capture was produced in a fresh context against Skill commit `5f8b37a7b45b1fd6d37f455d534e38d10dc18bf4` and Skill SHA-256 `9cfcdd025b05705c7d0c607255b85433f0c140e1ad2db3e1ed45b6b27861369b`. There was one run per case. The runtime exposed the provider and runner but not the exact model snapshot, temperature, or seed; the capture metadata says so rather than guessing.

The first paid-campaign run asked for budget but omitted the equally material platform choice. That unedited failure is preserved under [`evals/results/v0.1.0/iteration-1`](../evals/results/v0.1.0/iteration-1/), and the Skill was repaired before all eight final cases were rerun. From that point, the published three-case set became a post-fix regression set, not unseen comparative evidence.

The raw final outputs were not edited. During scoring, two evaluator defects were also found and fixed: the parser contradicted the documented blank-line shape, and the structure check did not recognize domain-equivalent image-prompt sections. Regression tests now cover both. See the [result index](../evals/results/v0.1.0/README.md) and machine-readable reports for exact checks and provenance hashes.

最终记录均在全新上下文中，基于上述 Skill Commit 与文件哈希生成，每个案例只运行一次。运行环境未公开精确模型快照、temperature 与 seed，因此元数据明确记录为 `not exposed`，没有猜测。第一轮付费广告案例只询问预算而遗漏同样关键的平台选择；该原始失败被保留，并直接触发 Skill 修复。修复后，三个原 held-out 案例只作为公开回归集使用，不再声称是未见比较证据。

## What is not measured / 不测量内容

Passing the contract checks does not establish:

- factual accuracy of the target AI's downstream answer;
- user preference or productivity improvement;
- legal, medical, financial, security, or professional correctness;
- identical behavior across model versions or sampling settings; or
- support for an untested runtime, tool, or integration.

Those questions require repeated, matched comparisons, qualified human review where appropriate, and a larger externally contributed data set.

## Reproduce / 复现

Run the deterministic gate:

```bash
python -X utf8 scripts/validate_repo.py
python -X utf8 -m unittest discover -s tests -v
```

Score a directory of captured outputs:

```bash
python -X utf8 scripts/evaluate_contract.py \
  --cases evals/cases/development.json \
  --captures evals/results/v0.1.0/final/development \
  --json-report evals/results/v0.1.0/final/development-report.json
```

See [`evals/README.md`](../evals/README.md) for the capture format, commands, and interpretation rules.

## Retired development claim / 已撤回的开发结论

An earlier internal evaluation selected some outputs produced before the final scope and high-stakes boundary repair, while describing them as validation of the repaired Skill. That evidence was removed from the public release tree and is not used for `v0.1.0`. Git history remains the audit trail.

早期内部评测在最终范围和高风险边界修复后，仍选用了部分修复前输出，却将其描述为最终版本证据。该材料已从公开 Release 树中移除，不再用于 `v0.1.0`；Git 历史仍保留审计记录。
