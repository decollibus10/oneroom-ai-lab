# E01 · Can repeated context change a vote without new evidence?

Revision 1 · Synthetic experiment · [Taxonomy](../taxonomy.md)

**Counting rows favored CSV by 3 to 2. Counting one vote per origin favored JSON by 2 to 1.**

## Inputs and comparison

An invented draft says CSV. Two other origins, spec and check, say JSON. Replay the draft twice. Count the five rows, then count the three unique origin labels. Each label always carries the same value.

## Reproduce

All inputs were created for the [echoes function](../examples/handoff.py). From the repository root run `python3 examples/handoff.py` with Python 3.12. Find this line in the output.

```text
E01 votes CSV/JSON: raw=3/2 unique=1/2
```

## Interpretation

The apparent winner changes solely because the draft appears three times. The experiment measures vote sensitivity. It cannot determine the correct format.

**Try this in your tests.** Preserve the source label through summarization. Test whether replay changes the vote. If one label carries conflicting values, resolve its history before deduplicating.

**Limits.** One invented replay pattern. Distinct labels cannot establish independence or factual accuracy.

The [Python reference for collections.Counter](https://docs.python.org/3/library/collections.html#collections.Counter) documents the operation used here. The result comes from the synthetic fixture above.
