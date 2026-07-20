# Prompt Master for Anything — Design Specification

## 1. Goal / 目标

Create a public, bilingual AI skill named `prompt-master-for-anything` that turns a user's brief description of a scenario and purpose into two ready-to-use prompts:

创建一个可公开发布的双语 AI Skill：`prompt-master-for-anything`。用户只需描述使用场景和用途，Skill 即生成两个可直接使用的提示词版本：

1. **Concise Universal / 精简通用版** — short, provider-neutral, and immediately usable.
2. **Advanced Max / 高阶顶配版** — comprehensive role, context, workflow, constraints, output contract, and quality checks.

## 2. Intended Users and Triggers / 用户与触发方式

Use the skill when a user asks to create, improve, restructure, translate, or adapt a prompt for any task or mainstream AI system. Accept rough ideas, incomplete prompts, business scenarios, creative tasks, research requests, coding tasks, and agent workflows.

当用户要求创建、优化、重构、翻译或适配提示词时触发。输入可以是简单想法、不完整指令、业务场景、创作任务、研究任务、编程任务或智能体工作流。

Do not execute the generated prompt's underlying task unless the user separately asks for execution. The skill's primary job is prompt architecture.

## 3. Repository Architecture / 仓库结构

```text
prompt-master-for-anything/
├── README.md
├── README.zh-CN.md
├── LICENSE
└── skill/
    └── prompt-master-for-anything/
        ├── SKILL.md
        ├── agents/
        │   └── openai.yaml
        └── references/
            ├── platform-adaptation.md
            └── examples.md
```

- Keep the Skill body concise and provider-neutral.
- Put platform-specific adaptation rules and detailed examples in one-level references.
- Keep public installation and usage documentation at the repository root, outside the Skill folder.
- Use the MIT License for unrestricted public reuse with attribution and warranty disclaimer.

## 4. Prompt Compilation Workflow / 提示词编译流程

For each request, perform the following sequence:

1. **Detect language and output mode** — respond in the user's language; provide bilingual prompt output only when requested.
2. **Extract explicit requirements** — identify purpose, task, audience, inputs, context, constraints, target model, tone, format, and success criteria.
3. **Infer implicit requirements** — add only conventional, low-risk requirements that materially improve usability.
4. **Resolve uncertainty** — ask one to three concise questions only when a missing decision would materially change the prompt; otherwise state compact assumptions and continue.
5. **Check instruction coherence** — remove duplication, reconcile contradictions by priority, and replace unverifiable or impossible instructions with observable requirements.
6. **Adapt by capability** — use the target system's known capabilities when supplied; otherwise produce provider-neutral instructions and avoid fabricated tools, context limits, or unsupported controls.
7. **Generate both versions** — produce the concise version first and the advanced version second.
8. **Run a quality gate** — check completeness, consistency, actionability, safety, output-testability, and portability before returning the prompts.

## 5. Inference Policy / 隐性需求补全规则

Infer requirements when they are low-risk and normally expected, such as:

- audience-appropriate tone;
- a clear deliverable and output structure;
- relevant edge cases and failure handling;
- factual uncertainty labels and source requirements for research;
- validation steps for code, analysis, or calculations;
- preservation of user-provided facts, terminology, and scope.

Do not silently infer decisions that can change cost, legality, security, public publication, external communication, destructive actions, or the user's strategic intent. Ask before locking in those decisions.

## 6. Model Adaptation / 模型适配

Support ChatGPT/OpenAI models, Claude, Gemini, DeepSeek, Qwen, Codex, GitHub Copilot, and other instruction-following systems through a capability-first approach:

- Prefer plain Markdown structure that transfers across providers.
- Use system/developer/user role separation only when the target supports it.
- Include tool-use instructions only when tools are actually available.
- Avoid brittle claims about exact context windows, model versions, hidden reasoning, sampling parameters, or provider-specific syntax unless the user supplies confirmed requirements.
- Convert unsupported controls into behavioral instructions in the prompt body.

## 7. Output Contract / 输出格式

Return exactly these sections unless the user asks for a different format:

````text
## Assumptions / 已补全假设
(Include only when assumptions materially affect the prompt.)

## Concise Universal Version / 精简通用版
```prompt
...
```

## Advanced Max Version / 高阶顶配版
```prompt
...
```

## Usage Note / 使用说明
(One short note only when platform placement or variables need explanation.)
````

Do not add prompt diagnosis, sales language, filler, repeated explanations, or a long preamble unless requested.

## 8. Advanced Prompt Structure / 高阶版结构

Build the advanced version from only the applicable modules:

1. Role and operating stance
2. Objective and definition of success
3. Context and audience
4. Inputs and variable placeholders
5. Required workflow
6. Decision and inference rules
7. Constraints and scope boundaries
8. Tool and evidence policy
9. Output schema
10. Quality-control checklist
11. Failure and clarification behavior

Omit irrelevant modules instead of filling them with generic boilerplate.

## 9. Failure Handling / 异常处理

- If the request lacks a usable objective, ask one focused question.
- If instructions conflict, preserve the highest-priority user intent and disclose the resolution as an assumption.
- If the requested model is unknown, use provider-neutral Markdown and state no model-specific claims.
- If the user requests unsafe or disallowed content, preserve the legitimate goal and generate a safe alternative prompt.
- If the user provides an existing prompt, retain correct domain details while repairing its architecture.

## 10. Acceptance Criteria / 验收标准

The repository is complete when:

- the folder name and YAML `name` are exactly `prompt-master-for-anything`;
- `SKILL.md` has valid frontmatter with only `name` and `description`;
- `agents/openai.yaml` has valid quoted interface strings and a default prompt that explicitly invokes `$prompt-master-for-anything`;
- English and Simplified Chinese README files provide equivalent installation and usage guidance;
- both output versions are mandatory and materially different in depth;
- the Skill mirrors the user's language and supports explicit bilingual output;
- platform adaptation does not assume unavailable features;
- examples cover at least one Chinese request and one English request;
- the official `quick_validate.py` check passes;
- no placeholders, generated junk, secrets, or machine-specific paths exist in tracked public files;
- the local repository has clean Git status after the implementation commit.

## 11. Non-Goals / 非目标

- Do not build a web application, API, or prompt-management database.
- Do not bundle provider credentials or require external services.
- Do not promise a universally optimal prompt across all model versions.
- Do not execute generated prompts automatically.
- Do not publish to a remote GitHub repository without explicit authorization and an identifiable destination.

## 12. Design Decision / 设计决策

Use one bilingual Skill rather than separate English and Chinese copies. A single source of truth prevents behavior drift, reduces maintenance, and still supports localized triggering and output. Use references for platform notes and examples so the core Skill remains concise.
