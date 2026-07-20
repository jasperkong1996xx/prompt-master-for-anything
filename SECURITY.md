# Security Policy / 安全政策

Prompt Master for Anything is an instruction-only Agent Skill. It does not operate a hosted service, collect telemetry, or require credentials. Security reports are still important when repository content or packaging could put users at risk.

Prompt Master for Anything 是一个仅包含指令的 Agent Skill，不运行托管服务、不收集遥测数据，也不需要凭据。但如果仓库内容或分发方式可能危及用户，仍应按安全问题报告。

## Supported versions / 支持版本

| Version | Security updates |
|---|---|
| Current `main` branch | Yes |
| Latest tagged release | Yes |
| Older releases | No |

Only the latest tagged release and current `main` branch receive security fixes. 仅最新 Release 和当前 `main` 分支接收安全修复。

## In scope / 安全问题范围

- instructions or bundled content that unexpectedly expose credentials, personal data, or confidential prompt content;
- prompt-injection paths that cause the Skill itself to ignore its safety or capability boundaries;
- malicious or unexpected executable content in an installation bundle, script, dependency, or CI workflow;
- repository or release supply-chain compromise; and
- a reproducible way to turn a seemingly safe request into clearly harmful compiled instructions despite the documented guardrails.

包括：泄露凭据或隐私、绕过 Skill 自身边界的提示词注入、安装包或 CI 中的恶意可执行内容、供应链受损，以及可复现的安全防护绕过。

Normal output-quality problems, formatting mistakes, feature requests, and inaccurate platform guidance are not security vulnerabilities. Please use the relevant issue form instead.

普通输出质量、格式错误、功能建议或平台说明错误不属于安全漏洞，请使用对应 Issue 表单。

## Report privately / 私下报告

Use GitHub's **Report a vulnerability** option on the repository's Security tab:

<https://github.com/jasperkong1996xx/prompt-master-for-anything/security/advisories/new>

Include:

- the affected commit, tag, and file;
- a minimal reproducible input or installation path;
- expected and observed behavior;
- realistic impact; and
- suggested mitigation, if known.

请提供受影响版本与文件、最小复现步骤、预期和实际行为、现实影响，以及已知的缓解建议。

Do not include real secrets, personal data, client prompts, or harmful payloads beyond the minimum needed to reproduce the issue. If private vulnerability reporting is unavailable, open a public issue containing no exploit or sensitive details and ask the maintainer to establish a private channel.

请勿提交真实密钥、个人资料、客户提示词或超出最小复现需求的有害内容。如果无法使用私密漏洞报告，请仅创建不含利用细节和敏感信息的公开 Issue，请维护者建立私下沟通渠道。

## Response / 响应方式

Maintainers aim to acknowledge complete reports within five business days, assess severity, coordinate a fix and release when warranted, and credit reporters who request recognition. This is a best-effort community project, not a guaranteed service-level agreement. Please allow a reasonable remediation window before public disclosure.

维护者将尽力在五个工作日内确认完整报告，并评估严重程度、协调修复和发布；这属于社区项目的尽力响应，并非服务等级承诺。公开披露前请预留合理修复时间。

