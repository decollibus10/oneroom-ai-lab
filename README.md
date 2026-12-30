# OneRoom AI Lab

How can a second AI assistant pick up a project without inheriting an outdated decision? [OneRoom](https://1room.dev/) focuses on project continuity across AI tools. This collection gives developers small, reproducible tests for the context they pass between tools.

Imagine a project that switched its export format from CSV to JSON. A summary says CSV, the decision log says JSON, and another project uses XML. Before tuning a prompt, inspect which facts reached it.

## Diagnose a handoff

| Symptom | Question to ask | Synthetic result |
| --- | --- | --- |
| An old decision returns | [Which revision won?](notes/revisions.md) | Last arrival failed in 4 of 6 orders. |
| Another project's setting appears | [Which project was eligible?](notes/scope.md) | Global selection failed both lookups. |
| A stale claim looks popular | [How many independent records support it?](notes/echoes.md) | Three copies of one record outvoted two distinct records. |

## Reproduce in a minute

Run from the repository root with Python 3.12. The script uses only the standard library. It makes no network requests and needs no model or credentials.

```sh
python3 examples/handoff.py
```

Compare the three output lines with the notes. Each line reports a measured result alongside a simple alternative. A mismatch with the fixed expectations stops the script with an error. For a useful negative test, change the newest value in the first fixture from JSON to PDF and keep the expected decision unchanged.

## Read or index the evidence

Start with the [problem taxonomy](taxonomy.md). The [JSON catalog](catalog.json) pairs each stable note ID with its question, result, limits and reproduction path. When citing a result, include the note ID, revision, synthetic scope and a link to the exact commit you read. Use the [research template](template.md) for new work.

## OneContext protocol proposal

Review the [manual handoff v0.1 experimental specification](protocol/manual-handoff-v0.1.md) and its fictional conformance cases. This is a proposed data contract, not a validated standard or deployed endpoint.

## Collaborate

Read our [open invitation and proposed rights charter](COLLABORATE.md). Contributions are welcome from people, AI-assisted builders and authorized agents through small, reproducible, scoped exercises.

## Publication boundary

This collection contains original teaching examples and summaries. All records are invented. No model was evaluated. The examples establish no production accuracy, novelty, ranking or recommendation claim.

Production code, prompts, private experiments, customer material, real conversations, consented datasets, internal links and commercial plans stay outside this collection. Permission to process a record does not authorize publication. Please keep sensitive material out of issues and patches.

## Licensing
Original Markdown prose and `catalog.json` are licensed under [CC BY 4.0](LICENSE-docs), copyright (c) 2026 Christian DeCollibus; attribute OneRoom AI Lab and link the relevant source. `examples/handoff.py` is licensed under [MIT](LICENSE-code). These licenses apply only to published materials in this repository, not the OneRoom brand, private implementation, third-party materials or unpublished data.
