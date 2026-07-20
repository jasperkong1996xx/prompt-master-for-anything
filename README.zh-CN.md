# Prompt Master for Anything

[English](README.md)

## 功能

Prompt Master for Anything 是一个双语 Agent Skill，可将场景、粗略想法或不完整指令转换为两份可直接复制使用的提示词。它可创建、改进、重写、翻译、结构化或适配英文和中文提示词。它会遵循明确的语言要求；否则会跟随用户的语言。

## 输出模式

每次完成的提示词编译——无论是直接完成，还是在必要澄清后完成——都会按以下顺序包含两份具有规范名称的提示词区块：

1. **Concise Universal / 精简通用版** — 任务、必要输入、关键约束和确切交付物。
2. **Advanced Max / 高阶顶配版** — 目标与背景、输入与假设、特定任务的方法、约束与质量标准、输出结构，以及回退行为。

该 Skill 为目标 AI 返回提示词；它不会自行执行后续任务。

## 为 Codex/兼容 agents 的运行时安装

在仓库根目录中，将随附的 Skill 目录复制到运行时的 skills 目录。以下示例使用约定的 `~/.agents/skills/` 位置（Windows 的平台等价路径为 `$HOME\.agents\skills`）。

PowerShell：

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force .\skill\prompt-master-for-anything "$HOME\.agents\skills\prompt-master-for-anything"
```

POSIX shell：

```sh
mkdir -p ~/.agents/skills
cp -R skill/prompt-master-for-anything ~/.agents/skills/
```

如果兼容 Agent Skills 的运行时不会自动发现新安装的 Skill，请重启或重新加载该运行时。

## 使用示例

在兼容的运行时中按名称调用此 Skill：

```text
Use $prompt-master-for-anything to turn my scenario into concise and advanced prompts.

Create a prompt for reviewing a TypeScript pull request. Focus on security, correctness, evidence, and minimal fixes.
```

中文请求示例：

```text
使用 $prompt-master-for-anything：为一家新开的精品咖啡店制定小红书开业内容方案。需要真实克制的语气，并标记缺失信息。
```

更多模式请参阅随附的[示例](skill/prompt-master-for-anything/references/examples.md)和[平台适配指南](skill/prompt-master-for-anything/references/platform-adaptation.md)。

## 模型兼容性

兼容 Agent Skills 的运行时可以安装和使用此 Skill。其他聊天产品可以将 [SKILL.md](skill/prompt-master-for-anything/SKILL.md) 用作可复用的指令提示词，但并不会因此自动兼容 Agent Skills 格式。在这些产品中，请按照其已记录的提示词工作流程粘贴或适配指令文本。

## 仓库结构

```text
skill/prompt-master-for-anything/
├── SKILL.md                         # Skill 指令和输出约定
├── agents/openai.yaml               # 运行时展示元数据
└── references/
    ├── examples.md                  # 英文和中文示例
    └── platform-adaptation.md       # 基于已知能力的平台适配指南
```

## 限制

- 此 Skill 可以改善提示词结构，但不能保证目标模型的能力、工具访问权限、准确性或策略决定。
- 它依赖已提供或已观察到的平台能力，不会编造工具或集成。
- 当缺失信息会实质改变提示词时，它会询问一个聚焦问题；否则使用安全假设或占位符。
- 仅在明确要求时才生成双语提示词内容。

## 许可证

本项目采用 [MIT License](LICENSE) 授权。
