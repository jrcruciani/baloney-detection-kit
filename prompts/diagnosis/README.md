# Prompt Toolkit

[Robopsychology](https://github.com/jrcruciani/robopsychology) is the source of
truth for the shared method, cards, catalog and worksheets. This offline snapshot
records the source commit and file hashes in [upstream.json](upstream.json).
Do not edit generated files here. From BDK's root, review the upstream diff,
check out the intended clean revision and run:

```sh
python scripts/sync_diagnosis.py ../robopsychology
python scripts/sync_diagnosis.py ../robopsychology --check
pytest tests/test_prompt_catalog_mirror.py tests/test_prompts.py
```

Review additions and removals before committing. No model or network is needed.
BDK renders the strict appendix; naturalistic mode in the cards refers to the
upstream examples, not a BDK CLI flag. The preventive prompts remain BDK's.

| Artifact                                                                   | Purpose                                                    |
| -------------------------------------------------------------------------- | ---------------------------------------------------------- |
| [`cards/`](cards/)                                                         | One operational card per diagnostic prompt                 |
| [`catalog.yaml`](catalog.yaml)                                             | Human-facing mirror of the machine-readable prompt catalog |
| [`../../framework/diagnosis/guide.md`](../../framework/diagnosis/guide.md) | Full prompt text, rationale, and epistemic note            |

The reference CLI uses the packaged copy at
[`../../src/bdk/data/prompts.yaml`](../../src/bdk/data/prompts.yaml). Tests
assert that both YAML catalogs stay in sync.

## How to use a card

1. Read **When to use** and **When not to use**.
2. Fill the required inputs, if any.
3. Copy the source prompt from `../../framework/diagnosis/guide.md` or `catalog.yaml`.
4. Run the prompt manually.
5. Read Observed claims as evidence candidates and Inferred claims as
   hypotheses.
6. Escalate only when the result is vague, high-stakes, or behaviorally
   suspicious.
