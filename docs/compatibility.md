# Compatibility / 兼容性

Last verified / 最近验证：**2026-07-20**

This matrix separates three different claims: the repository can be discovered as an Agent Skill, the Skill can run inside a particular runtime, and the generated prompt can target a named AI product. These claims are not interchangeable.

本矩阵区分三类声明：仓库可被 Agent Skills 工具发现、Skill 可在某个运行环境中安装运行，以及生成的提示词可面向某个 AI 产品。这三者不能混为一谈。

| Surface / 环境 | Status / 状态 | Evidence and supported path / 证据与使用方式 |
|---|---|---|
| Official Skill validator | **Verified / 已验证** | `python -X utf8 .../quick_validate.py skills/prompt-master-for-anything` passes on Windows; CI repeats validation on Windows and Ubuntu. |
| GitHub CLI discovery and publishing | **Verified / 已验证** | `gh skill publish --dry-run`, remote preview of `prompt-master-for-anything@v0.1.0`, and a pinned clean `--dir` install passed on Windows on 2026-07-20. |
| Agent Skills CLI discovery | **Verified / 已验证** | `npx.cmd --yes skills add jasperkong1996xx/prompt-master-for-anything --list` and an isolated project install both discovered and copied the complete Skill on Windows on 2026-07-20. |
| Codex Agent Skills | **Verified / 已验证** | Package structure, metadata, deterministic contract tests, fresh-context forward runs, and clean installation to both a custom directory and `.agents/skills/` were checked for `v0.1.0`. |
| Claude Code Agent Skills | **Not yet tested / 尚未测试** | The repository follows the portable Agent Skills layout; no runtime-compatibility claim is made yet. |
| Gemini CLI Agent Skills | **Not yet tested / 尚未测试** | Community installation reports are welcome. |
| Cursor or GitHub Copilot skill support | **Not yet tested / 尚未测试** | Use only if the installed product documents compatible Agent Skills loading. |
| ChatGPT, Claude, or Gemini chat products | **Standalone prompt / 独立提示词** | Paste the appropriate self-contained section from [`standalone/prompt-master-for-anything.md`](../standalone/prompt-master-for-anything.md). This is not an installation claim. |
| Prompts targeting ChatGPT/OpenAI API, Claude, Gemini, DeepSeek, Qwen, Codex, or Copilot | **Capability-conditional / 按能力适配** | The Skill can structure prompts for these targets, but mentions tools, files, browsing, multimodality, or structured output only when the capability is supplied or observed. |

## Status definitions / 状态定义

- **Verified / 已验证:** reproduced by a maintainer with a dated command or captured run.
- **Community-reported / 社区报告:** reproduced by a contributor but not yet independently verified by a maintainer.
- **Not yet tested / 尚未测试:** plausible from the format or documentation, but no compatibility claim is made.
- **Standalone prompt / 独立提示词:** usable as pasted instructions; the product does not need to load the Agent Skill package.

## Report a compatibility result / 提交兼容性结果

Use the repository's **Platform correction** issue form. Include the product and version, operating system, installation command, discovery result, a minimal redacted invocation, and first-party documentation for any platform capability claim.

请使用仓库的 **Platform correction** Issue 表单，并提供产品与版本、操作系统、安装命令、发现结果、脱敏后的最小调用示例，以及所有平台能力声明对应的官方文档。
