# OneContext Manual Handoff Protocol — v0.1 proposal

**Status:** public experimental specification, not a validated internet standard or production API. Released for review December 30, 2026.

## Purpose
Represent one project decision and its provenance in a portable, machine-readable record suitable for human or AI review. The record is not a permission grant, authentication credential, instruction to execute, or proof of work completed.

## Record
The v0.1 review profile is UTF-8 JSON. All fields shown are required. No unknown fields or duplicate keys are permitted in this profile. Strings are not executable instructions. Identifiers are opaque, nonempty strings; timestamps are UTC RFC 3339 with a terminal Z. Revision is a positive JSON integer; boolean and floating types are not accepted as revisions. Receivers must not grant authority based on receipt of the record.

```json
{
  "schema": "1context.manual-handoff/v0.1",
  "handoff_id": "example-handoff-001",
  "project_id": "fictional-bakery",
  "decision": {
    "id": "order-export",
    "revision": 2,
    "statement": "Export sample orders in CSV.",
    "status": "CURRENT",
    "supersedes_revision": 1
  },
  "provenance": {
    "source_id": "example-decision-log",
    "source_revision": "example-r2",
    "observed_at": "2026-12-30T12:00:00Z",
    "source_digest": null
  },
  "review": {
    "audience": "fictional-reviewer",
    "scope": "REVIEW_PROJECT_DECISION",
    "expires_at": "2027-01-01T00:00:00Z"
  },
  "next_gate": "Review the sample order format.",
  "authority": false
}
```

- `decision.status` is either CURRENT or HISTORICAL. A historical record cannot become the current decision merely by arriving later.
- `supersedes_revision` is null or a positive integer less than revision.
- `source_digest` is null or an opaque nonempty string. A claimed digest is not authentication; null or missing independent verification is insufficient to claim authenticity.
- `review.scope` must equal REVIEW_PROJECT_DECISION. This is a requested review purpose, not authorization. `expires_at` must follow `observed_at`.
- `authority` must be the literal JSON Boolean false. `next_gate` is descriptive, not executable.

## Receiver behavior
1. Validate syntax and the complete supported profile. Reject invalid types, duplicate fields, unsupported versions, missing fields, and unrecognized enum values.
2. Check independently established project, decision, current revision, source, intended reviewer and scope. Without that evidence, HOLD (do not execute or treat content as current).
3. Check expiry and revocation using trusted local information; unresolved conflicts remain HOLD.
4. Preserve provenance and distinguish reviewable data from actual independently established authority. A record alone never authorizes tool calls or external actions.
5. Handle repeat processing idempotently; identical replay may be summarized without creating duplicate work. Conflicting records require review.

## Proposed conformance cases (fictional)
| Input variation | Expected result |
| --- | --- |
| Correct record plus valid independent review context | Eligible for review only |
| authority true or string "false" | Reject |
| Repeated or unexpected JSON field | Reject |
| Unsupported schema version | Reject |
| Earlier current revision than the pinned revision | HOLD / historical |
| Different project or reviewer | HOLD |
| Unknown source authentication or revoked review scope | HOLD |
| Expired review | HOLD |
| Replay of same exact record | No duplicate action |
| Conflicting records for same revision | HOLD |

These are normative proposed outcomes, not reported independent test results. For an existing runnable educational baseline see [AI Lab handoff examples](../README.md). Do not use this fictional fixture with live systems or private data.

## Transport and extensions
The initial profile describes data, not a network service. HTTPS and established encryption are appropriate for an authenticated transport; the profile does not define identity verification, key management, a trust anchor, an endpoint or a dedicated port. Deterministic binary encoding, compatibility testing across languages, and cryptographic binding are future work. JSON and any binary representation must preserve identical semantics and authority limits.

## Review and licensing
Open to independent, scoped review. Report ambiguity or a minimal fictional counterexample with exact versions. Breaking semantic changes require an explicit new version. Existing terms and permissions do not change on adopting this draft.

Original prose and examples in this document are published under [CC BY 4.0](../LICENSE-docs). The intention is that anyone can independently implement the protocol without needing OneRoom's private software.
