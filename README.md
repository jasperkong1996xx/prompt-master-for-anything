<p align="center">
  <img src="assets/social-preview.svg" alt="Prompt Master for Anything — one rough idea becomes two production-ready prompts" width="100%">
</p>

<h1 align="center">Prompt Master for Anything</h1>

<p align="center"><strong>A bilingual prompt compiler — not a prompt library.</strong></p>
<p align="center">One rough idea → <strong>Concise Universal</strong> + <strong>Advanced Max</strong>, without invented AI capabilities.</p>

<p align="center">
  <a href="https://github.com/jasperkong1996xx/prompt-master-for-anything/actions/workflows/validate.yml"><img src="https://github.com/jasperkong1996xx/prompt-master-for-anything/actions/workflows/validate.yml/badge.svg" alt="Validation"></a>
  <a href="https://github.com/jasperkong1996xx/prompt-master-for-anything/releases"><img src="https://img.shields.io/github/v/release/jasperkong1996xx/prompt-master-for-anything?display_name=tag" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/jasperkong1996xx/prompt-master-for-anything" alt="MIT License"></a>
  <a href="https://skills.sh/jasperkong1996xx/prompt-master-for-anything"><img src="https://skills.sh/b/jasperkong1996xx/prompt-master-for-anything" alt="skills.sh"></a>
</p>

<p align="center"><a href="README.zh-CN.md">简体中文</a> · <a href="#install">Install</a> · <a href="#evidence-not-hype">Evidence</a> · <a href="CONTRIBUTING.md">Contribute</a></p>

## What makes it different

Prompt Master for Anything compiles a scenario, purpose, existing prompt, or half-formed idea into two prompts for another AI. It does not execute the downstream task.

| Built-in behavior | What it means |
|---|---|
| **Two useful depths** | A portable, fast **Concise Universal** prompt and a structured, rigorous **Advanced Max** prompt. |
| **Scope and count lock** | If you ask for six items, both versions request exactly six—Advanced becomes deeper, not larger. |
| **English + 中文** | Mirrors English or Mandarin Chinese and produces fully bilingual prompts only when requested. |
| **Capability-safe adaptation** | Adapts only to capabilities supplied or observed; it does not invent tools, plugins, model limits, or integrations. |
| **Proportionate clarification** | Asks one focused question only when a material decision cannot safely become a placeholder. |

<p align="center">
  <img src="assets/demo.gif" alt="20-second flow from a rough brief to Concise Universal and Advanced Max" width="900">
</p>

<details>
<summary><strong>See a compact before/after example</strong></summary>

**Rough request**

```text
Create a prompt for exactly 6 Xiaohongshu launch topics for a new coffee shop. Keep the tone authentic and do not invent business metrics.
```

**Concise Universal / 精简通用版**

```text
Create exactly 6 Xiaohongshu launch topics for a new coffee shop using the supplied city, location, differentiators, audience, opening date, offer, and available media. For each topic, provide a title, key message, visual direction, and interaction prompt. Keep the tone authentic and restrained; do not invent traffic, sales, or reviews. Mark missing facts as [TO PROVIDE].
```

**Advanced Max / 高阶顶配版**

```text
Objective: Create exactly 6 distinct Xiaohongshu launch topics for [SHOP NAME] in [CITY/AREA], using only supplied facts.

Inputs: differentiators, audience, opening date, offer, and available media. Mark unavailable facts as [TO PROVIDE].

Method: Balance the same 6 topics across pre-launch, opening day, and sustained discovery. Give each topic one clear audience value and avoid duplicated angles, hard-sell language, or unsupported performance claims.

Output: One table with exactly 6 rows and these fields: stage, title, key message, visual direction, interaction prompt. Add no separate deliverables. Before submitting, verify that the table has exactly 6 complete rows and contains no invented traffic, sales, or review data.
```

</details>

## Install

### Official GitHub CLI (recommended)

Preview the Skill before installing it:

```bash
gh skill preview jasperkong1996xx/prompt-master-for-anything prompt-master-for-anything
```

Install it for Codex at user scope:

```bash
gh skill install jasperkong1996xx/prompt-master-for-anything prompt-master-for-anything --agent codex --scope user
```

Change `--agent codex` to another host listed by `gh skill install --help`. To pin the release, use `prompt-master-for-anything@v0.1.0`.

### Alternative: Agent Skills CLI

```bash
npx skills add jasperkong1996xx/prompt-master-for-anything --skill prompt-master-for-anything -g -y
```

If PowerShell blocks `npx.ps1`, use `npx.cmd` with the same arguments. Verify the global installation:

```bash
npx skills list -g --json
```

Update or remove an Agent Skills CLI installation later:

```bash
npx skills update prompt-master-for-anything -g
npx skills remove prompt-master-for-anything -g -y
```

### Manual installation

```bash
git clone https://github.com/jasperkong1996xx/prompt-master-for-anything.git
```

PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force .\prompt-master-for-anything\skills\prompt-master-for-anything "$HOME\.agents\skills\prompt-master-for-anything"
```

POSIX shell:

```bash
mkdir -p ~/.agents/skills
cp -R prompt-master-for-anything/skills/prompt-master-for-anything ~/.agents/skills/
```

Restart or reload the runtime if it does not discover newly installed skills automatically.

## Use it

Invoke it by name in a compatible runtime:

```text
Use $prompt-master-for-anything to compile this request into concise and advanced prompts:

Review a TypeScript pull request for security and correctness. Report evidence and minimal fixes only.
```

Chinese:

```text
使用 $prompt-master-for-anything：

为一家新开的精品咖啡店创建恰好 6 个小红书开业选题，不虚构经营数据。
```

For chat products that do not install Agent Skills, paste the appropriate self-contained section from [standalone/prompt-master-for-anything.md](standalone/prompt-master-for-anything.md). Pasting `SKILL.md` alone is not the supported fallback because the installable Skill uses bundled references.

## Platform approach

The package contains capability-first patterns for prompts targeting ChatGPT/OpenAI API, Claude, Gemini, DeepSeek, Qwen, Codex, and GitHub Copilot. A named platform is not treated as proof that browsing, files, tools, structured output, image input, or any other feature is available.

See the dated [compatibility matrix](docs/compatibility.md) for what has actually been tested. “Prompt target” and “installable runtime” are different claims.

## Evidence, not hype

This repository uses:

- the official Skill validator in explicit UTF-8 mode;
- deterministic repository and output-contract tests on Windows and Ubuntu;
- five locked development cases plus a separate held-out set;
- captured runtime/model metadata for recorded forward runs; and
- explicit separation between format compliance and downstream usefulness.

Read [Evaluation](docs/evaluation.md) and the executable [evaluation harness](evals/README.md). These checks do **not** prove universal prompt superiority, factual accuracy, or equal behavior across every model version.

**v0.1.0 release gate:** 8/8 unedited fresh-context captures satisfied all published observable checks—5/5 development cases and 3/3 post-fix regression cases, with one run per case. The [raw captures and reports](evals/results/v0.1.0/README.md) include an earlier failed run that directly triggered a Skill repair. This is contract conformance, not a downstream-quality score.

Run the local gate:

```bash
python -X utf8 scripts/validate_repo.py
python -X utf8 -m unittest discover -s tests -v
```

## Project layout

```text
skills/prompt-master-for-anything/   Installable Agent Skill
standalone/                          Self-contained chat-product prompt
tests/                               Deterministic regression tests
evals/                               Locked cases and capture schema
scripts/                             UTF-8 validation and evaluation tools
assets/                              Social preview and visual demo
docs/                                Compatibility and evaluation notes
```

## Contribute

English, Chinese, and bilingual contributions are welcome. Useful contributions include a redacted failure case, a first-party platform correction, a natural bilingual example, or an installation report. Start with [CONTRIBUTING.md](CONTRIBUTING.md), the [roadmap](ROADMAP.md), or [GitHub Discussions](https://github.com/jasperkong1996xx/prompt-master-for-anything/discussions).

New here? Pick a [scoped good first issue](https://github.com/jasperkong1996xx/prompt-master-for-anything/issues?q=is%3Aissue%20state%3Aopen%20label%3A%22good%20first%20issue%22). If the Skill saves you repeated prompt rewrites, star the repository so more builders can discover it.

Security-sensitive reports belong in [private vulnerability reporting](SECURITY.md), not a public issue.

## Limitations

- Better prompt structure cannot guarantee a target model's accuracy, safety, policy decision, or tool access.
- High-stakes prompts stay analytical and require governing sources or qualified human review when material.
- Platform behavior changes; unverified capabilities remain placeholders or provider-neutral instructions.
- The Skill compiles prompts. It does not execute the generated prompt's underlying task.

## License

[MIT](LICENSE) © Prompt Master for Anything contributors.
