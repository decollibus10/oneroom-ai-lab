# Project context failure modes

Start with a single expected answer and the records supplied to the next tool. Freeze the input and change one rule at a time.

| ID | Problem | Invariant to test | Smallest useful change |
| --- | --- | --- | --- |
| [S01](notes/scope.md) | Scope leakage | An unrelated project cannot alter the result. | Add a higher revision under another project. |
| [R01](notes/revisions.md) | Stale state | Delivery order cannot change the latest approved decision. | Reverse the last two arrivals. |
| [E01](notes/echoes.md) | Repeated evidence | Replaying one source cannot increase its vote count. | Repeat a single source record twice. |

## When symptoms overlap

If a handoff returns XML instead of JSON, first check whether XML came from a different project. Exclude ineligible records before comparing revisions. If the remaining records form a single decision history, use its authoritative revision order. If they are separate observations, inspect their origins before counting votes. A vote cannot supersede an approved decision.

If there is no eligible record, leave the answer unknown. If two approved records share a revision and disagree, surface the conflict. The examples assume clean labels and distinct revisions. Those two edge cases need separate tests.
