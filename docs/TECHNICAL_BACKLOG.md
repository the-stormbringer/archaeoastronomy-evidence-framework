# Public technical backlog

Only software tasks belong here. Scientific tasks and publication plans are maintained privately. This backlog does not imply scientific validation.

| ID | Status | Work block | Deliverable and acceptance |
|---|---|---|---|
| DEV-01 | Implemented; bounded synthetic tests | CSV comparison primitive | Exact identity/shape checks and explicitly scoped finite absolute tolerances; tests cover missing output, mismatch, scope leakage and invalid tolerance. |
| DEV-02 | Planned | Generic execution contract | Document versioned input/output paths, hashes, settings and units; validate malformed contracts with synthetic fixtures. No study-specific names or fixed case counts. |
| DEV-03 | Planned; after DEV-02 | Isolated runner and provenance | Execute a toy pipeline in a new output directory; record revision/input hashes; fail on input mutation, timeout or existing outputs; do not capture secrets. |
| DEV-04 | Planned | Reusable geometry utilities | Explicit coordinate/angle conventions, missing/degenerate behavior and independently checked synthetic known-answer cases. No case tables or inferential claims. |
| DEV-05 | Planned; after DEV-02 | Evidence-record and adapter interfaces | Typed generic records with dependency validation; prove cycle, missing-input and unsupported-acceptance rejection using invented examples. |
| DEV-06 | Planned; after DEV-03/04/05 | Synthetic integration example | Clean-clone toy run exercising interfaces, artifacts and failure recovery without private inputs; document exactly what it verifies. |
| DEV-07 | Planned; after DEV-06 | Packaging and contributor readiness | Stable module/API documentation, compatibility policy, release checks and explicit licensing decision before broader software reuse. |

Assign one bounded packet at a time. A new contributor should not attempt private case reconstruction from this backlog. Stop when the assigned deliverable is ready; return technical evidence and limitations.
