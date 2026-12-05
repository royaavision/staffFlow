# Deliverable 1.1 — StaffFlow vision, scope and decision notes

## 1. Vision statement

StaffFlow aims to help an **HR officer in a small organisation** make clearer and more reliable employee-leave decisions. In a **controlled single-operator demonstration using fictional employees and approved leave periods**, the officer should be able to inspect whether one employee is available during a selected date range and understand why a proposed leave record would be accepted or rejected. The immediate goal is a narrow, observable HR workflow that prevents conflicting approved leave for the same employee; the project does **not** claim to be a production payroll platform, an authenticated multi-user HR service or an official leave-policy engine.

## 2. Product goal and immediate iteration goal

- **Product goal:** A maintainable small HR application that organises employee information, approved leave, and later attendance/payroll information through distinct object responsibilities.
- **Next iteration goal (Sprint 1):** Demonstrate a **read-only employee-availability enquiry** on one employee and one period, with clear outcomes and evidence that the enquiry does not change stored leave records.
- **Actor and value:** An HR officer needs an availability answer before recording approved leave, reducing accidental overlapping leave entries.

## 3. Scope boundary table

| Category required by brief | StaffFlow capability | Status and consequence |
|---|---|---|
| **Baseline Starter Capability** | Proposed small domain model for `Employee`, `LeavePeriod`, `LeaveRequest`, `LeaveCoordinator`; a fictional dataset containing E01 and E02 and sample approved leave records | **DESIGNED / SIMULATED, NOT CODED.** A reviewer can trace the behaviour on paper; no working app or database is claimed. |
| **Selected Next Vertical Slice (Sprint 1)** | US-03: HR officer checks availability of one employee for one inclusive-start/exclusive-end period, without changing stored records | Define input/output contract, five acceptance examples, test specification and a simple read-only interaction; optional implementation after the design is reviewed. |
| **Deliberately Deferred Capabilities** | Actual login and permissions, employee self-service, leave balances, pending/manager approval workflow, cancellation, expiry, attendance, salary calculations, MySQL persistence, external calendar integration, concurrency protection, responsive GUI | Excluded from the controlled enquiry. Separate requirements and tests must be agreed before implementation. |

**Important:** The wireframes describe *proposed screens*, not already implemented functionality. The baseline is a proposed design/fixture, not a pre-existing Java or Python starter supplied by the lecturer.

## 4. Fixed constraints vs temporary assumptions vs open questions

### Constraints / agreed design boundaries

- Coursework milestone requires Git repository, Markdown documents, UML, backlog, acceptance examples, three wireframes, capacity plan, team policies, automated documentation gate and peer-review evidence.
- Two-student team, based on module leader's newer classroom instruction; StaffFlow title reported accepted.
- Milestone 1 can be planning and OO modelling first; complete programming is optional.
- Initial modelling demonstrates **encapsulation, class responsibilities, valid periods and safe read-only enquiry**. Future implementation will target more than ten meaningful classes with inheritance and polymorphism.
- The proposed technical choice is **Python** for a later desktop GUI/service layer and **MySQL** for later storage; **the language and database are implementation preferences, not completed work or a newly asserted lecturer mandate**.

### Temporary assumptions (explicitly revisitable)

| ID | Assumption for the controlled scenario | Why it helps now | Revisit trigger / owner |
|---|---|---|---|
| AS-01 | A single HR officer operates the demonstration; no simultaneous writers | Makes sequential overlap reasoning inspectable | Before multi-user/concurrent use — team with lecturer |
| AS-02 | Employees E01 and E02 are fictional known identifiers | Avoids introducing a directory service before enquiry design | Before accepting arbitrary employee IDs — domain-design lead |
| AS-03 | All stored leave records are **approved and active**; pending/cancelled states are out of scope | Makes availability meaning precise | When adding leave approval or cancellation — both members |
| AS-04 | Date intervals are `[start, end)`, whole calendar days; touching boundaries do not overlap | Makes the adjacency example deterministic | If lecturer/stakeholder requests inclusive end dates or partial-day leave — both members |
| AS-05 | Proposed in-memory records are sufficient for the demonstration | Keeps domain rules inspectable | As soon as records must survive restart or be shared — repository lead |

### Open questions to clarify, not silently decide

1. Will the final application need employee self-service, or only HR-officer access? **Deferred to later scope.**
2. Should pending leave block availability? **Not in this demo; requires an approval policy before that feature is built.**
3. Are public holidays and working days counted specially? **Not included; requires HR policy.**
4. Does Dr. Polla require Java rather than Python in later coding milestones? **Confirm before implementation.**

## 5. Decision Note DN-01 — Use controlled fictional, in-memory data first

| Field | Decision |
|---|---|
| Question | Must the first vertical slice depend on a database? |
| Choice | Plan a single-process, in-memory list of fictional approved leave records for the initial design/demo; implement MySQL only after the domain rules and test examples are stable. |
| Rationale | Separates the behavioural question (does the period overlap?) from database setup and connectivity. Easier to trace, test and review. |
| Alternative considered | Start with MySQL tables and CRUD immediately. Rejected for first slice because it introduces persistence concerns unrelated to basic period checking. |
| Current limitation | Records would be lost on restart; cannot demonstrate shared state or transaction safety. No persistence exists yet in this milestone. |
| Explicit revisit trigger | When the project requires saving data across runs, multiple users or a demonstrable database requirement. |
| Validation needed | Team reviews the acceptance examples and confirms they can be simulated without a database. |

## 6. Decision Note DN-02 — Separate read-only availability from leave creation

| Field | Decision |
|---|---|
| Question | Can the team reuse the "record approved leave" method to check availability? |
| Choice | Model `checkAvailability(employeeId, start, end)` as a read-only operation; `recordApprovedLeave(...)` is a separate state-changing command. |
| Rationale | The user needs to inspect availability without accidentally creating or deleting records; the two operations have different responsibilities. |
| Alternative considered | Create a temporary leave record and undo it. Rejected because it mutates state and rollback could fail. |
| Current limitation | Checks only local approved records for a known employee and period; it does not verify staffing coverage, leave allowance, public holidays or concurrent requests. |
| Explicit revisit trigger | When incorporating leave balances, approval rules, shared storage or multiple HR users. |
| Validation needed | Acceptance examples AQ-01–AQ-05 assert both the answer and unchanged before/after records. |

## 7. Evidence and status

This document is a **Sprint 0 proposal**, not implementation evidence. Approval of the project title and two-student team were reported by Ruya. Specific operational policy and proposed technical choices require team confirmation. GitHub run links, names and peer review are documented separately only after they occur.
