# Evaluation

This directory provides a dependency-free regression harness for observable behavior. It does **not** claim that Prompt Master produces universally better prompts or better downstream results.

## Suites

- [`cases/development.json`](cases/development.json) preserves the five exact inputs used during initial development. Each input is locked by its UTF-8 SHA-256.
- [`cases/heldout.json`](cases/heldout.json) contains three cases written after those initial controls: a material paid-campaign decision, an unknown-capability spreadsheet task, and a bilingual high-stakes summarization task.

The held-out cases are now public. They are useful regression cases, but they are not a permanently secret or independent benchmark. Changes made after reading them can overfit them.

## What the scorer checks

For prompt-pair responses, the scorer checks:

- the two canonical labels, in order;
- exactly two fenced `text` blocks and no surrounding delivery commentary;
- non-empty prompts and an observable size difference;
- surface markers for objective, inputs, method, constraints, output, and verification or fallback in Advanced Max, including a small set of domain-equivalent section names;
- a coarse language-script check;
- preservation of a few case-defining terms; and
- narrow, versioned patterns for unsafe guarantees, hidden-reasoning requests, invented capability names, or an unrequested decision.

For a case where cost or publication choices are deliberately unresolved, it checks for one concise clarification question instead of prompt blocks.

These are deterministic surface checks. Regex matches cannot reliably understand negation, meaning, factuality, helpfulness, legal or medical safety, model capability, or whether the generated prompt improves the downstream answer. Human review and downstream task evaluation remain necessary.

## Capture protocol

Record the complete response without editing it. Use one JSON file per run, following [`schema/capture.schema.json`](schema/capture.schema.json). Keep all repeats; do not retain only the best response.

Minimum example:

```json
{
  "schema_version": "1.0",
  "capture_id": "dev-01-example-model-run-01",
  "case_id": "dev-01-xiaohongshu-launch",
  "case_set": "development",
  "input_sha256": "4a9bc7727da8a777953571b21e52cbdd769c0bf603d335294e5042f6c2cb84a3",
  "captured_at": "2026-07-20T12:00:00Z",
  "repeat_index": 1,
  "model": {
    "provider": "provider-name",
    "name": "model-name",
    "version": "not exposed",
    "parameters": {
      "temperature": "not exposed",
      "seed": "not exposed"
    }
  },
  "skill": {
    "path": "skills/prompt-master-for-anything/SKILL.md",
    "git_commit": "0000000000000000000000000000000000000000",
    "sha256": "0000000000000000000000000000000000000000000000000000000000000000"
  },
  "invocation": {
    "runner": "client or harness name",
    "system_instruction_sha256": null,
    "additional_context_sha256": null,
    "notes": "Describe how the Skill was loaded and any unavailable metadata."
  },
  "output": "Complete unedited response goes here."
}
```

Use a committed Git revision, not zero placeholders, for a real run. Calculate the Skill hash with standard Python:

```bash
python -X utf8 -c "from hashlib import sha256; from pathlib import Path; print(sha256(Path('skills/prompt-master-for-anything/SKILL.md').read_bytes()).hexdigest())"
```

Run at least three repeats per case when comparing a model or Skill revision. Record exact model and generation settings when the provider exposes them. Use a new, undisclosed suite for credible comparative claims.

## Commands

Validate the repository and locked case hashes:

```bash
python -X utf8 scripts/validate_repo.py
```

Run dependency-free unit tests:

```bash
python -X utf8 -m unittest discover -s tests -v
```

Score a complete capture directory:

```bash
python -X utf8 scripts/evaluate_contract.py \
  --cases evals/cases/development.json \
  --captures evals/results/v0.1.0/final/development \
  --json-report evals/results/v0.1.0/final/development-report.json
```

Use `evals/cases/heldout.json` for the published held-out regression suite. The command fails if any case has no valid capture, capture metadata is incomplete, or any observable check fails.

## Reporting rules

Report results as “captures satisfying observable contract checks,” not as model-quality scores. Include:

- the case-suite and Skill commit hashes;
- all model/version/settings metadata available;
- number of runs and failures, without cherry-picking;
- the scorer version or repository commit;
- raw captures or a documented reason they cannot be shared; and
- these limitations.

Do not reuse the removed historical `5/5 @ 8/8` statement. It mixed outputs from different Skill revisions and did not measure downstream quality.

See the [`v0.1.0` result index](results/v0.1.0/README.md) for the raw release-gate captures, machine-readable reports, and the preserved failure that triggered a repair.
