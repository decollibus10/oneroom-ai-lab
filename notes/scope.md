# S01 · Can a second project change the first project’s settings?

Revision 1 · Synthetic experiment · [Taxonomy](../taxonomy.md)

**Global selection missed both Fern settings. Restricting candidates to Fern missed 0 of 2.**

## Inputs and comparison

Two invented projects use the same keys. Fern expects JSON and light. Reed expects XML and dark. Reed has a higher local revision for both. For each Fern key, compare the highest revision across projects with the highest eligible revision inside Fern. Count wrong values.

## Reproduce

All inputs were created for the [scope function](../examples/handoff.py). From the repository root run `python3 examples/handoff.py` with Python 3.12. Find this line in the output.

```text
S01 errors: global=2/2 scoped=0/2
```

## Interpretation

The global rule returns XML and dark. Comparing unrelated revision counters lets Reed control both answers.

**Try this in your tests.** Add an unrelated project with a larger revision to a regression fixture. Verify the original answer stays fixed. Enforce permissions independently before retrieval.

**Limits.** Project labels are trusted. This test does not evaluate access controls or authorization.

The [Python reference for max](https://docs.python.org/3/library/functions.html#max) documents the operation used here. The result comes from the synthetic fixture above.
