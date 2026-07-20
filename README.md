# Prompt Master for Anything

[简体中文](README.zh-CN.md)

## What it does

Prompt Master for Anything is a bilingual Agent Skill that turns a scenario, rough idea, or incomplete instruction into two copy-ready prompts. It can create, improve, rewrite, translate, structure, or adapt prompts in English or Chinese. It follows an explicit language request; otherwise it mirrors the user's language.

## Output modes

Every completed prompt compilation—either immediately or after required clarification—contains these two canonical, ordered prompt blocks:

1. **Concise Universal / 精简通用版** — the task, essential inputs, key constraints, and exact deliverable.
2. **Advanced Max / 高阶顶配版** — objective and context, inputs and assumptions, a task-specific method, constraints and quality criteria, an output schema, and fallback behavior.

The Skill returns prompts for the target AI; it does not perform the downstream task itself.

## Installation for Codex/agents-compatible runtimes

From the repository root, copy the included Skill directory into your runtime's skills directory. The examples below use the conventional `~/.agents/skills/` location (on Windows, the platform equivalent is `$HOME\.agents\skills`).

PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force .\skill\prompt-master-for-anything "$HOME\.agents\skills\prompt-master-for-anything"
```

POSIX shell:

```sh
mkdir -p ~/.agents/skills
cp -R skill/prompt-master-for-anything ~/.agents/skills/
```

Restart or reload the Agent Skills-compatible runtime if it does not discover newly installed Skills automatically.

## Usage examples

Invoke the Skill by name in a compatible runtime:

```text
Use $prompt-master-for-anything to turn my scenario into concise and advanced prompts.

Create a prompt for reviewing a TypeScript pull request. Focus on security, correctness, evidence, and minimal fixes.
```

For a Chinese request:

```text
使用 $prompt-master-for-anything：为一家新开的精品咖啡店制定小红书开业内容方案。需要真实克制的语气，并标记缺失信息。
```

See the bundled [examples](skill/prompt-master-for-anything/references/examples.md) and [platform adaptation guidance](skill/prompt-master-for-anything/references/platform-adaptation.md) for more patterns.

## Model compatibility

Agent Skills-compatible runtimes can install and use this Skill. Other chat products may use [SKILL.md](skill/prompt-master-for-anything/SKILL.md) as a reusable instruction prompt, but they are not automatically compatible with the Agent Skills format. In those products, paste or adapt the instruction text according to their documented prompting workflow.

## Repository structure

```text
skill/prompt-master-for-anything/
├── SKILL.md                         # Skill instructions and output contract
├── agents/openai.yaml               # Runtime display metadata
└── references/
    ├── examples.md                  # English and Chinese examples
    └── platform-adaptation.md       # Capability-safe platform guidance
```

## Limitations

- The Skill can improve prompt structure but cannot guarantee the target model's capabilities, tool access, accuracy, or policy decisions.
- It relies on supplied or observed platform capabilities and does not invent tools or integrations.
- When missing information would materially change the prompt, it asks one focused question; otherwise it uses safe assumptions or placeholders.
- Bilingual prompt content is produced only when explicitly requested.

## License

This project is licensed under the [MIT License](LICENSE).
