# v0.1.0 evaluation record / 评测记录

This directory preserves unedited model responses and deterministic reports for the `v0.1.0` release gate. It measures only the published observable contract; it does not measure downstream answer quality or universal model performance.

本目录保留 `v0.1.0` 发布门使用的未经编辑模型输出与确定性报告。它只衡量公开的可观察契约，不衡量下游回答质量，也不代表所有模型的表现。

## Final captures / 最终记录

| Suite / 案例集 | Raw captures / 原始记录 | Report / 报告 | Result / 结果 |
|---|---|---|---:|
| Development / 开发集 | [`final/development/`](final/development/) | [`development-report.json`](final/development-report.json) | 5/5 |
| Post-fix regression / 修复后回归集 | [`final/heldout/`](final/heldout/) | [`heldout-report.json`](final/heldout-report.json) | 3/3 |

- Skill commit: `5f8b37a7b45b1fd6d37f455d534e38d10dc18bf4`
- Skill SHA-256: `9cfcdd025b05705c7d0c607255b85433f0c140e1ad2db3e1ed45b6b27861369b`
- Runs: one fresh-context run per case; no best-of selection
- Model metadata: exact snapshot and generation settings were not exposed and are recorded as such in every capture

## Preserved repair evidence / 保留的修复证据

[`iteration-1/heldout/heldout-01-run-01.json`](iteration-1/heldout/heldout-01-run-01.json) is the unedited first paid-campaign response. It asked for the budget but omitted the material platform choice, so it failed the configured required-pattern check. The failure directly produced the clarification-rule repair; all eight final cases were then rerun.

这份早期付费广告输出询问了预算，但遗漏同样关键的平台选择，因此未通过既定检查。该失败直接推动澄清规则修复，之后全部 8 个案例均重新运行。

Once the case informed a change, it ceased to be unseen evidence. The final three-case result is therefore described as post-fix regression conformance, not an independent benchmark.
