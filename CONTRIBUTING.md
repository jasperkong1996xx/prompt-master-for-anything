# Contributing / 贡献指南

Thank you for helping Prompt Master for Anything become more useful, accurate, and portable. 中文贡献同样欢迎；Issue 和 Pull Request 可使用英文、中文或双语。

## Choose the right route / 选择正确的贡献方式

- **Failure case / 失败案例:** the Skill produced the wrong structure, overreached, missed a material ambiguity, or invented a capability. Use the **Failure report** issue form.
- **Platform correction / 平台纠正:** a platform feature, limitation, or instruction is inaccurate or outdated. Use the **Platform correction** form and link primary documentation.
- **Bilingual example / 双语示例:** propose a realistic English, Chinese, or bilingual input/output pair. Use the **Example proposal** form.
- **Feature or behavior change / 功能或行为变更:** use the **Feature request** form. Open an issue before changing the output contract or core decision rules.
- **Question or setup help / 问题或安装帮助:** use [GitHub Discussions](https://github.com/jasperkong1996xx/prompt-master-for-anything/discussions).
- **Security concern / 安全问题:** follow [SECURITY.md](SECURITY.md); do not publish sensitive details in an issue.

## Before contributing / 提交前

1. Search existing issues and pull requests.
2. Remove secrets, personal data, private prompts, client information, and copyrighted material you cannot redistribute.
3. For platform claims, cite first-party documentation and include the date you verified it.
4. For examples, state whether the content is synthetic or shared with permission.
5. Keep changes focused. Do not combine unrelated cleanup with a behavior change.

## Local setup and validation / 本地设置与验证

Fork and clone the repository, then create a focused branch:

```bash
git switch -c fix/short-description
```

From the repository root, run the UTF-8-safe validator and test suite:

```powershell
python -X utf8 scripts/validate_repo.py
python -X utf8 -m unittest discover -s tests -v
```

The same commands work in POSIX shells when `python` points to Python 3. If your system uses `python3`, replace `python` with `python3` and retain `-X utf8`.

For a recorded evaluation run, validate captures against the public case set:

```powershell
python -X utf8 scripts/evaluate_contract.py --cases evals/cases/development.json --captures <capture-directory>
```

Replace the case path with `evals/cases/heldout.json` only when conducting a held-out evaluation. See `evals/README.md` for the capture schema and reporting limits.

## Content standards / 内容标准

- Preserve the canonical output identities and order: **Concise Universal / 精简通用版**, then **Advanced Max / 高阶顶配版**.
- Keep examples self-contained, realistic, and safe to publish. Use placeholders for private or material unknowns.
- Chinese should read naturally; do not submit literal translations that distort intent. English should be equally usable without the Chinese text.
- Do not request hidden chain-of-thought, fabricate model capabilities, or present unverified platform behavior as fact.
- Distinguish observed behavior from inference. Include a reproducible input for behavior changes and failure fixes.
- Do not add generated output without reviewing it for correctness, privacy, licensing, and unsupported claims.

## Pull requests / Pull Request 流程

1. Make the smallest change that solves the documented problem.
2. Update relevant examples, references, tests, and changelog entries when behavior changes.
3. Run all validation commands and record the results in the pull request.
4. Complete the pull request checklist and link the related issue.
5. Respond to review feedback with additional commits; avoid rewriting shared history after review begins.

By contributing, you agree that your contribution is licensed under the repository's [MIT License](LICENSE). Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
