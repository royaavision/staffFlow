# Deliverable 1.4 — Low-fidelity wireframes and capacity-aware Sprint 1 plan

## 1. Design notes and screen conventions

These are **three low-fidelity table/sketch wireframes**, not screenshots of implemented GUI screens. Dates are displayed as `YYYY-MM-DD`, with a clear note that the end date is **exclusive**. The demo uses fictional E01 (Sara) and E02 (Dalia). The screen for **read-only enquiry** must never create, remove or edit an approved-leave record.

## 2. Wireframe A — Submit an approved leave request

> Designed interface for the future `recordApprovedLeave` operation; **not implemented in Milestone 1**.

| **StaffFlow — HR Leave Request** | **Input / description** |
|---|---|
| Employee ID | `[ E01                       ]` |
| Employee name (read-only example) | `Sara` |
| Start date (included) | `[ 2027-01-10                ]` |
| End date (excluded) | `[ 2027-01-12                ]` |
| Date help | `This covers 10 and 11 January only.` |
| Action | `[ RECORD APPROVED LEAVE ]` |
| Information | `Controlled demo, fictional employees only. No real approval workflow.` |

**Interaction contract:** On submit, validate known ID and `start < end`, then check same-employee conflicts. Do not create a record on invalid or overlapping requests. Accepted requests produce a single new record.

## 3. Wireframe B — Confirmation or rejection outcome

| **StaffFlow — Leave Request Result** | **Content** |
|---|---|
| Status | `[ CONFIRMED ]` or `[ REJECTED_CONFLICT ]` or `[ INVALID_PERIOD ]` |
| Employee | `E01 — Sara` |
| Requested interval | `[2027-01-10, 2027-01-12)` |
| If confirmed | `Approved leave LR001 recorded.` |
| If conflict | `Leave conflicts with an existing approved period. No record created.` |
| If invalid | `End date must be later than start date. No record created.` |
| Actions | `[ NEW LEAVE REQUEST ]  [ CHECK AVAILABILITY ]` |

**Important:** The confirmation screen is not proof that a write occurred. A later behavioural test must inspect the stored record count and contents after both success and rejection.

## 4. Wireframe C — Read-only employee-availability enquiry (first planned slice)

| **StaffFlow — Check Employee Availability** | **Input / description** |
|---|---|
| Employee ID | `[ E01                       ]` |
| Start date (included) | `[ 2027-01-12                ]` |
| End date (excluded) | `[ 2027-01-14                ]` |
| Action | `[ CHECK AVAILABILITY ]` |
| Result | `AVAILABLE` / `UNAVAILABLE` / `INVALID_PERIOD` / `UNKNOWN_EMPLOYEE` |
| Explanation | `Available — no overlapping approved leave for E01.` |
| State message | `Read-only enquiry: no leave record was created, deleted or edited.` |
| Next step | `[ CLOSE ]` (no implicit booking) |

**Interaction contract:** Query one known employee and one valid period; return a result with a short reason. Do not call the record-creation operation. The availability check is not a reservation or leave approval.

## 5. Sprint 1 goal, selection and release outlook

**Iteration goal:** Demonstrate a controlled, read-only availability enquiry for one employee and a date period, supported by concrete acceptance examples and a reviewable design.

- **Now / Sprint 0:** Agree scope, initial OO model, story card, examples, wireframes, team policy and repository document gate.
- **Next / Sprint 1:** Refine the read-only contract, optionally code a console proof of concept, specify/execute tests as feasible, run review and demonstrate the thin slice.
- **Later:** Employee registration, approved-leave recording, leave history, cancellation, persistence, GUI and eventual broader HR functions.

**No forecast is a guarantee.** If coding is omitted, the team must not call a paper walkthrough a running implementation.

## 6. Capacity-aware Sprint 1 task breakdown — Template C.6

> **Planning proposal, not claimed actual availability.** Because the free hours of both students were not confirmed, the hours below are a **provisional planning scenario** for the team to confirm or replace before submission. The team must not present unconfirmed hours as personal timesheet evidence.

### Capacity

| Person | Proposed available person-hours in Sprint 1 | Confirmation required |
|---|---:|---|
| Ruya Hashim Muhammad | 8 | Provisional estimate; student confirmation pending |
| Israa Fateh Qasim | 8 | Provisional estimate; student confirmation pending |
| **Total capacity** | **16** | — |

**Coordination and administration reserve:** 3 person-hours (=18.75% of 16; within ~15–20% requested).  
**Net planning budget:** 16 − 3 = **13 person-hours**.

### Forecast work

| Work package | Lead (proposed) | Estimated person-hours | Evidence expected |
|---|---|---:|---|
| Contract and acceptance-example refinement | Ruya Hashim Muhammad | 2 | Agreed inputs, results, five acceptance examples |
| OO modelling and read-only responsibility review | Israa Fateh Qasim | 2 | Updated UML and invariant notes |
| Optional miniature demo/prototype or scripted simulation | Israa and Ruya | 2 | Demo trace or runnable program, correctly labelled |
| Arrange–Act–Assert acceptance-check specification | Ruya Hashim Muhammad | 2 | Check plan includes output **and unchanged state** |
| Peer PR review, integration, documentation and walkthrough rehearsal | Both | 2 | Real review comment, check links, rehearsal notes |
| **Selected work** | — | **10** | — |

**Unallocated uncertainty buffer:** 13 − 10 = **3 person-hours** (not automatically assigned to new features).  
**Full accounting:** 3 coordination reserve + 10 planned work + 3 buffer = **16 hours**.

### Calendar and skill constraints

- Two-person team: one member prepares initial requirements/backlog, the other initial UML/wireframes; **both review each other's work**.
- The team is developing its experience with OOP, Git and testing. Schedule a short pair walkthrough of the query before claiming the concept is understood.
- Peer review is a dependency: the author should request review while the other member is available, not after all time is consumed.
- This plan is for a future **Sprint 1**. It is not a claim that these hours were spent on Sprint 0.

### When to replan

If the query requires unanticipated authentication, real payroll rules, a database or more than two extra person-hours, the two students will keep the approved **read-only single-employee scope**, record the issue, and defer the extra feature. If a teammate cannot attend the review session, reschedule the review before marking work Done; do not fabricate a PR approval.

## 7. Contribution from Israa's screen-design draft

The three sketches in this document have also been redrawn as **visual wireframes** inspired by Israa's original Word draft. Their labels and dates have been aligned to the shared `[start, end)` period rule and January 2027 examples. These are design illustrations only.

![Wireframe A: record a leave period](../figures/wireframe-a-request.png)

![Wireframe B: leave request result](../figures/wireframe-b-result.png)

![Wireframe C: read-only employee availability](../figures/wireframe-c-availability.png)

## 8. Readiness / completion evidence

All three wireframes are provided as tables, which the specification permits. The capacity arithmetic is consistent, but student availability remains **provisional until both members confirm it**. No GUI, actual Sprint 1 review, executable availability code or hosted test result is claimed here.
