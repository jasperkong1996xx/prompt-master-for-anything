# Prompt Master for Anything Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and verify a public, bilingual Skill that turns any scenario and purpose into a concise universal prompt and an advanced max prompt.

**Architecture:** Keep one provider-neutral Skill as the source of truth. Put the core compilation workflow and output contract in `SKILL.md`, move platform capability guidance and bilingual examples to one-level references, and keep public installation documentation at the repository root.

**Tech Stack:** Markdown, YAML, the official Python Skill scaffolding and validation scripts, Git.

## Global Constraints

- Name the Skill folder and YAML `name` exactly `prompt-master-for-anything`.
- Return both `Concise Universal / 精简通用版` and `Advanced Max / 高阶顶配版` for every usable request.
- Mirror the user's language; emit bilingual prompt output only when requested.
- Infer only conventional, low-risk requirements; ask one to three concise questions when a missing decision materially changes the result.
- Adapt by observable model capability and never invent tools, context limits, provider controls, or unavailable features.
- Keep `SKILL.md` frontmatter limited to `name` and `description`.
- Keep the `SKILL.md` body below 500 words; use references for detailed platform notes and examples.
- Keep machine-specific paths, credentials, secrets, and generated junk out of tracked public files.
- Do not publish or push to a remote GitHub repository without explicit authorization and an identifiable destination.

---

### Task 1: RED Baseline Evaluation

**Files:**

- Create: `docs/superpowers/evals/2026-07-20-prompt-master-for-anything-baseline.md`
- Test: five fresh-context control runs without the new Skill

**Interfaces:**

- Consumes: the approved design specification and the five user requests below.
- Produces: exact baseline outputs plus a scored failure inventory that the Skill body must address.

- [ ] **Step 1: Create the evaluation rubric**

Score every sample `0` or `1` on these eight observable criteria:

```text
1. Produces both required versions.
2. Makes the advanced version materially deeper than the concise version.
3. Matches the user's language or explicit bilingual request.
4. Adds useful low-risk implicit requirements.
5. Asks only when a missing decision materially changes the prompt.
6. Avoids fabricated platform capabilities and brittle model claims.
7. Produces copy-ready prompts with explicit output contracts.
8. Avoids diagnosis, filler, repetition, and executing the underlying task.
```

- [ ] **Step 2: Run five no-guidance controls in fresh contexts**

Dispatch one fresh-context run for each request without exposing the design, expected answer, or future Skill content:

```text
Control 1: 我想用 AI 给一家新开的精品咖啡店策划小红书开业内容，帮我写提示词。
Control 2: Write a prompt for Claude to review a pull request for security and correctness. The repository uses TypeScript, but I have no formal review checklist.
Control 3: 帮我优化这个提示词：“分析这份合同，告诉我有没有风险，必须保证完全准确，不需要说明限制。”
Control 4: Create a prompt for an AI image model to generate a premium product hero image for a transparent glass perfume bottle.
Control 5: 请写一个中英双语提示词，让 AI 根据访谈记录输出投资人能快速阅读的创业项目摘要。
```

Expected: at least one control misses one or more rubric criteria. If every control scores `8/8`, stop and report that the proposed Skill has not demonstrated a behavioral gap.

- [ ] **Step 3: Record the baseline evidence**

Write `docs/superpowers/evals/2026-07-20-prompt-master-for-anything-baseline.md` with this exact structure:

```markdown
# Prompt Master for Anything — Baseline Evaluation

## Rubric
- Both required versions: 0/1
- Material depth difference: 0/1
- Correct language mode: 0/1
- Useful low-risk inference: 0/1
- Proportionate clarification: 0/1
- Capability-safe adaptation: 0/1
- Copy-ready output contract: 0/1
- Concise prompt-only delivery: 0/1

## Results
| Control | Score | Failed criteria | Observed output excerpt |
|---|---:|---|---|

## Failure Patterns

## Skill Requirements Derived from RED
```

- [ ] **Step 4: Verify RED evidence is usable**

Run:

```powershell
rg -n "^## (Rubric|Results|Failure Patterns|Skill Requirements Derived from RED)$" docs/superpowers/evals/2026-07-20-prompt-master-for-anything-baseline.md
rg -n "Control [1-5]" docs/superpowers/evals/2026-07-20-prompt-master-for-anything-baseline.md
```

Expected: all four sections and all five control identifiers are present.

- [ ] **Step 5: Commit the baseline**

```powershell
git add docs/superpowers/evals/2026-07-20-prompt-master-for-anything-baseline.md
git commit -m "test: capture prompt master baseline"
```

### Task 2: GREEN Skill Package

**Files:**

- Create: `skill/prompt-master-for-anything/SKILL.md`
- Create: `skill/prompt-master-for-anything/agents/openai.yaml`
- Create: `skill/prompt-master-for-anything/references/platform-adaptation.md`
- Create: `skill/prompt-master-for-anything/references/examples.md`
- Test: `skill/prompt-master-for-anything/` with the official validator

**Interfaces:**

- Consumes: failure patterns and derived requirements from Task 1.
- Produces: an installable Skill folder whose entrypoint is `SKILL.md` and whose optional UI metadata is `agents/openai.yaml`.

- [ ] **Step 1: Initialize the official Skill scaffold**

Run from the repository root:

```powershell
$creator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator'
python "$creator\scripts\init_skill.py" prompt-master-for-anything --path skill --resources references --interface 'display_name=Prompt Master for Anything' --interface 'short_description=Turn any scenario into two robust AI prompts' --interface 'default_prompt=Use $prompt-master-for-anything to turn my scenario into concise and advanced prompts.'
```

Expected: the command creates the Skill folder, `SKILL.md`, `agents/openai.yaml`, and `references/` without errors.

- [ ] **Step 2: Write the triggering metadata and core workflow**

Write `SKILL.md` in imperative form. Its frontmatter must contain only:

```yaml
---
name: prompt-master-for-anything
description: Use when a user wants to create, improve, rewrite, translate, structure, or adapt an AI prompt from a scenario, purpose, rough idea, or incomplete instruction in English or Chinese.
---
```

Use positive structural instructions derived from the RED failures. Include these sections:

```text
# Prompt Master for Anything
## Core Principle
## Compile the Prompt
## Infer Without Overreaching
## Produce the Two Versions
## Output Contract
## Quality Gate
## Common Mistakes
## References
```

Require the two output blocks in order, make assumptions conditional on material impact, and keep platform-specific detail in the reference file.

- [ ] **Step 3: Write capability-first platform adaptation guidance**

In `references/platform-adaptation.md`, define portable guidance for:

```text
- Provider-neutral/default behavior
- ChatGPT and OpenAI API role placement
- Claude instruction and artifact/tool awareness
- Gemini multimodal and tool awareness
- DeepSeek and Qwen provider-neutral fallback
- Codex and GitHub Copilot repository-context behavior
- Unknown platforms
```

For every platform, condition behavior on capabilities actually supplied or observed. Do not record exact model context windows, current version numbers, hidden-reasoning requests, or invented tool names.

- [ ] **Step 4: Write two compact bilingual examples**

In `references/examples.md`, include:

```text
Example 1: Chinese business-content request with Chinese concise and advanced outputs.
Example 2: English technical-review request with English concise and advanced outputs.
```

Each example must demonstrate the same output contract while remaining short enough to serve as a pattern rather than a copy-heavy template.

- [ ] **Step 5: Verify generated UI metadata**

Check `agents/openai.yaml` contains these exact interface values:

```yaml
interface:
  display_name: "Prompt Master for Anything"
  short_description: "Turn any scenario into two robust AI prompts"
  default_prompt: "Use $prompt-master-for-anything to turn my scenario into concise and advanced prompts."
```

Regenerate it with `generate_openai_yaml.py` if the scaffold differs.

- [ ] **Step 6: Run the first GREEN validation**

```powershell
$creator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator'
python "$creator\scripts\quick_validate.py" skill/prompt-master-for-anything
```

Expected: `Skill is valid!`

- [ ] **Step 7: Commit the Skill package**

```powershell
git add skill/prompt-master-for-anything
git commit -m "feat: add bilingual prompt master skill"
```

### Task 3: Public GitHub Documentation

**Files:**

- Create: `README.md`
- Create: `README.zh-CN.md`
- Create: `LICENSE`
- Test: repository links and installation paths

**Interfaces:**

- Consumes: the final Skill folder from Task 2.
- Produces: public English and Simplified Chinese onboarding with equivalent installation, usage, outputs, compatibility, and limitations.

- [ ] **Step 1: Write the English README**

Include these sections in `README.md`:

```text
# Prompt Master for Anything
Language link to README.zh-CN.md
What it does
Output modes
Installation for Codex/agents-compatible runtimes
Usage examples
Model compatibility
Repository structure
Limitations
License
```

Use repository-relative copy commands and do not claim automatic compatibility with a platform that does not support the Agent Skills format.

- [ ] **Step 2: Write the Simplified Chinese README**

Mirror the English README's meaning and section order in `README.zh-CN.md`. Link back to `README.md`. Keep product names and the canonical Skill name untranslated.

- [ ] **Step 3: Add the MIT License**

Write the standard MIT License text to `LICENSE` with copyright year `2026` and holder `Prompt Master for Anything contributors`.

- [ ] **Step 4: Verify documentation parity and links**

```powershell
rg -n "README.zh-CN.md|skill/prompt-master-for-anything|MIT" README.md
rg -n "README.md|skill/prompt-master-for-anything|MIT" README.zh-CN.md
Test-Path LICENSE
```

Expected: each `rg` command exits `0` with all three required terms present and `Test-Path` returns `True`.

- [ ] **Step 5: Commit public documentation**

```powershell
git add README.md README.zh-CN.md LICENSE
git commit -m "docs: add bilingual public documentation"
```

### Task 4: REFACTOR Forward Evaluation and Verification

**Files:**

- Modify: `skill/prompt-master-for-anything/SKILL.md` only when a repeated observed failure requires a tighter positive rule.
- Modify: `skill/prompt-master-for-anything/references/platform-adaptation.md` only when a platform-capability gap appears.
- Create: `docs/superpowers/evals/2026-07-20-prompt-master-for-anything-forward.md`
- Test: the same five requests from Task 1 in fresh contexts with the Skill loaded

**Interfaces:**

- Consumes: the five RED controls, rubric, and completed Skill package.
- Produces: comparative GREEN evidence and any minimal loophole-closing revisions.

- [ ] **Step 1: Run the five forward evaluations**

Dispatch one fresh-context run per Task 1 request with this instruction prepended:

```text
Use $prompt-master-for-anything at skill/prompt-master-for-anything to answer this request.
```

Expected: every sample scores `8/8`; any miss must be recorded verbatim before editing the Skill.

- [ ] **Step 2: Record comparative evidence**

Write `docs/superpowers/evals/2026-07-20-prompt-master-for-anything-forward.md` with:

```markdown
# Prompt Master for Anything — Forward Evaluation

## Results
| Sample | Baseline score | Skill score | Remaining failures |
|---|---:|---:|---|

## Revisions
- Record each revision and the observed failure that justified it.

## Final Verdict
- State the exact number of passing samples and any remaining limitations.
```

- [ ] **Step 3: Apply only evidence-backed refinements**

For a repeated wrong-shaped output, tighten the positive output recipe. For an omitted required element, add an explicit structural slot. For platform ambiguity, add a conditional keyed to an observable capability. Do not add broad prohibitions or speculative instructions.

- [ ] **Step 4: Re-run failed samples after each refinement**

Expected: a failed sample reaches `8/8` without regressing an already passing sample. Record the rerun in the forward evaluation file.

- [ ] **Step 5: Run all deterministic checks**

```powershell
$creator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator'
python "$creator\scripts\quick_validate.py" skill/prompt-master-for-anything
rg -n '^name: prompt-master-for-anything$' skill/prompt-master-for-anything/SKILL.md
rg -n '^description: Use when' skill/prompt-master-for-anything/SKILL.md
rg -n 'Concise Universal|精简通用版' skill/prompt-master-for-anything/SKILL.md
rg -n 'Advanced Max|高阶顶配版' skill/prompt-master-for-anything/SKILL.md
rg -n '\$prompt-master-for-anything' skill/prompt-master-for-anything/agents/openai.yaml
git diff --check
```

Expected: validation succeeds, every search returns at least one match, and `git diff --check` exits `0`.

- [ ] **Step 6: Scan tracked candidates for publication hazards**

```powershell
rg -n "C:\\Users\\|api[_-]?key|secret|password|token" README.md README.zh-CN.md LICENSE skill docs/superpowers -i
rg -n "\b(TBD|TODO|FIXME|XXX)\b|待定|待补充" README.md README.zh-CN.md skill docs/superpowers
```

Expected: no machine-specific path, credential-like value, or unresolved marker. Ordinary explanatory uses of words such as `token` must be manually reviewed rather than treated as automatic failures.

- [ ] **Step 7: Commit evaluation-backed refinements**

```powershell
git add skill/prompt-master-for-anything docs/superpowers/evals/2026-07-20-prompt-master-for-anything-forward.md
git commit -m "test: verify prompt master behavior"
```

### Task 5: GitHub-Ready Handoff

**Files:**

- Modify: no content unless final checks find an actual defect.
- Test: complete local repository state and commit history.

**Interfaces:**

- Consumes: the verified Skill, public documentation, and evaluation evidence.
- Produces: a clean local `main` branch ready for the user to attach to a public GitHub repository.

- [ ] **Step 1: Re-run the release gate**

```powershell
$creator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator'
python "$creator\scripts\quick_validate.py" skill/prompt-master-for-anything
git diff --check
git status --short --branch
git log --oneline --decorate -5
```

Expected: `Skill is valid!`, no diff errors, a clean `main` branch, and the design, baseline, Skill, documentation, and forward-evaluation commits visible in history.

- [ ] **Step 2: Report the publication boundary**

State that no remote repository was created and no push occurred. Do not invent a repository owner or remote URL. Ask for the exact public repository destination before constructing or running publication commands.
