# R01 · Can an old decision return when events arrive late?

Revision 1 · Synthetic experiment · [Taxonomy](../taxonomy.md)

**Last arrival chose a stale format in 4 of 6 orders. Highest revision did so in 0 of 6.**

## Inputs and comparison

Three invented approved revisions set the export format to TXT, CSV and finally JSON. JSON is the expected answer by construction. Enumerate all six delivery orders. Count each selection different from JSON as one error.

## Reproduce

All inputs were created for the [revisions function](../examples/handoff.py). From the repository root run `python3 examples/handoff.py` with Python 3.12. Find this line in the output.

```text
R01 errors: arrival=4/6 revision=0/6
```

## Interpretation

Only two orders end in revision 3. A late copy of revision 2 wins under last arrival even when revision 3 is already present.

**Try this in your tests.** Replay the same decision history in reverse and compare the selected value. If the source lacks a reliable order, request clarification before replacing an approved value.

**Limits.** One linear history with trusted revision numbers. Concurrent edits and ties are excluded.

The [Python reference for itertools.permutations](https://docs.python.org/3/library/itertools.html#itertools.permutations) documents the operation used here. The result comes from the synthetic fixture above.
