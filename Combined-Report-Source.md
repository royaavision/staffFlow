# StaffFlow

## SE506 Milestone 1 — Sprint 0 / Kickoff

**An Object-Oriented Human Resources Management System**

**Prepared by:** Ruya Hashim Muhammad and Israa Fateh Qasim  
**Module:** SE506 Object Oriented Development and Agile Practices  
**Module leader:** Dr. Polla Abdulhamid Fattah  
**Institution:** University of Kurdistan Hewlêr  
**Document status:** Combined planning and design report; no implementation or live GitHub review is claimed.

---

## What this report contains

This unified report combines Ruya's requirements and Agile planning with Israa's class-design and screen-design proposals. Where the drafts differed, the team has a single proposed convention: **date periods are `[start, end)`** and Sprint 1 targets a **read-only employee-availability enquiry**. The full editable material and document verification workflow are in the companion GitHub-ready ZIP.

**Required deliverables:**

1. 1.1 Project vision, scope and decision notes.
2. 1.2 OO domain model, UML diagram, invariants and request walkthroughs.
3. 1.3 Product backlog, story card, INVEST and five acceptance examples.
4. 1.4 Three wireframes and capacity-aware sprint plan.
5. 1.5 Team agreements, Definition of Done, repository/CI/review policies.

**Real-world evidence still outstanding:** GitHub PR, substantive teammate review, hosted CI run and Moodle submission.

---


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


---


# Deliverable 1.2 — Initial OO domain model, invariants and encapsulation

## 1. Domain scenario and baseline honesty

StaffFlow's controlled demonstration concerns an HR officer handling approved leave for fictional employees E01 and E02. A successful `recordApprovedLeave` creates **one** approved leave record only when the date period is valid and there is no approved leave overlap for that same employee. A **read-only** `checkAvailability` operation reports availability without changing records.

**No monolithic starter code was supplied for this custom HR domain, and the team has not yet implemented the following model.** The problems below are a **constructed diagnostic baseline** (an intentionally unsafe possible design) followed by a better proposed object design. We do not claim a refactor was executed.

## 2. Constructed starter monolith: smells and fixes

Imagine one `HRManager` class stores a public mutable `leaveRequests` list, accepts arbitrary dates, checks overlaps, formats printed messages and allows callers to change employee IDs directly.

| Starter design smell | What can go wrong? | Proposed OO correction |
|---|---|---|
| Public mutable leave list exposed to UI (`getLeaveRequests()` returns the live list) | Caller could clear/append records without validating | Private collection; give out unmodifiable/copy snapshot or narrow query method. In Python, later return immutable DTOs/tuples rather than raw mutable references. |
| Start and end dates accepted with no validation | Zero-day or reversed intervals may enter the records | `LeavePeriod` validates `start < end` at construction; no invalid instance is permitted. |
| Employee attributes publicly mutable | External code can replace IDs or create invalid identity | `Employee` validates a non-blank identifier and protects it from uncontrolled change. |
| Availability check implemented by temporarily adding then removing a record | Inquiry may modify state or fail to roll back | Independent read-only query over approved records. |
| One method validates dates, finds overlaps, stores records and assembles messages | Changing wording risks changing business rules; weak cohesion | Give period rules to `LeavePeriod`, state coordination to `LeaveCoordinator`, and output formatting to a separate presentation layer (later). |
| Duplicate overlap rules in several screens | One policy change could leave inconsistent decisions | Centralize overlap meaning in `LeavePeriod.overlaps`. |

## 3. Core domain classes and responsibilities

| Class | Main responsibility | State protected | Important behaviour |
|---|---|---|---|
| `Employee` | Represent one fictional employee and stable ID | `employeeId`, `fullName` | Validate employee ID on creation; provide controlled readers |
| `LeavePeriod` | Represent a valid calendar-day interval | `startInclusive`, `endExclusive` | Constructor validates end after start; `overlaps(other)` |
| `LeaveRequest` | Represent one approved leave record | `requestId`, employee association, `LeavePeriod` | Keep approved record details stable after creation |
| `LeaveCoordinator` | Coordinate approved leave and read-only enquiries | Private collection of employee and leave records | `recordApprovedLeave`, `checkAvailability`, `snapshot` |

A result such as `AVAILABLE`, `UNAVAILABLE`, `INVALID_PERIOD`, or `UNKNOWN_EMPLOYEE` is returned by the query; the final implementation may use a dedicated result type. The diagram below names `AvailabilityResult` and `RequestResult` as result types without requiring additional domain classes for this initial model.

## 4. Explicit invariants — rules that must remain true

1. **Period validity:** Every constructed `LeavePeriod` has `startInclusive < endExclusive`. Zero or negative durations are invalid.
2. **Consistent boundary convention:** Periods use `[start, end)`; two periods touching only at the end/start are not overlapping.
3. **No conflicts in approved leave:** For the same employee, no two stored approved `LeaveRequest` periods overlap. **The coordinator** enforces this because it can inspect other records; `LeavePeriod` alone cannot.
4. **Record identity:** Each stored request has a non-empty unique request ID; employee references use known sample employee IDs in the demo.
5. **No bypass:** External callers cannot directly mutate the coordinator's internal list.
6. **Read-only contract:** A call to `checkAvailability` leaves the number, IDs and data of all stored approved leave records unchanged regardless of result.

## 5. Initial UML class diagram

![Unified StaffFlow domain class diagram](docs/figures/unified-uml.png)

The following Mermaid model is the editable source for the same scoped class design.

*The editable Mermaid UML source is available in the companion Markdown document.*

### Reading this diagram

- `-` = private information; `+` = public operation.
- `LeaveCoordinator` can know zero or more `Employee` and store zero or more `LeaveRequest` objects.
- Each `LeaveRequest` is associated with one `Employee` and one `LeavePeriod` in the model.
- **Plain associations** are used intentionally. A reference/collection is not automatically UML composition; the scenario does not establish exclusive lifetime ownership for employee or period objects.
- Types in method signatures describe the *planned design* rather than working Java/Python functions. `RequestResult` / `AvailabilityResult` may later become enums or value objects.
- For a future realistic system, a repository/service boundary and employee registry can be introduced without making `Employee` responsible for querying all leave records.

## 6. Responsibility walkthrough A — valid request

**Given:** The fictitious HR register contains E01 ("Sara") and E02 ("Dalia"). There are no approved leave records for E01.  
**When:** HR submits `recordApprovedLeave(E01, 2027-01-10, 2027-01-12)`.

1. `LeaveCoordinator` confirms E01 is a known employee — employee identity responsibility (directory held by coordinator for now).
2. `LeavePeriod` validates `2027-01-10 < 2027-01-12` and applies the `[start, end)` convention — period invariant.
3. `LeaveCoordinator` asks the proposed period to compare with all approved leave records **for E01**. None overlap — cross-record invariant.
4. The coordinator creates and stores one `LeaveRequest`, assigning unique `LR001` — record identity and state change responsibility.
5. A `RequestResult` reports `CONFIRMED` with `LR001`. The next read-only enquiry for E01 on Jan 11–12 would be `UNAVAILABLE`.

**Expected state afterward:** Exactly one approved E01 leave record `[2027-01-10, 2027-01-12)`.

## 7. Responsibility walkthrough B — conflicting request

**Given:** `LR001` already reserves approved E01 leave `[2027-01-10, 2027-01-12)`.  
**When:** HR submits `recordApprovedLeave(E01, 2027-01-11, 2027-01-13)`.

1. `LeavePeriod` validates the requested interval; dates themselves are valid.
2. `LeaveCoordinator` finds E01's existing `LR001` and calls `LeavePeriod.overlaps`.
3. Both periods contain January 11, so they overlap; the coordinator rejects the new request.
4. No `LeaveRequest` is created or stored and **no new request identifier is allocated**.

**Expected result:** `REJECTED_CONFLICT`. **Expected state:** Still just `LR001`, unchanged.

### Boundary case — not a conflict

E01's next request `[2027-01-12, 2027-01-14)` is adjacent to `LR001` and therefore does **not** overlap; under other stated assumptions it may be confirmed.

## 8. Encapsulation, cohesion and coupling justification

- `LeavePeriod` has **high cohesion**: validity and overlap are both about one time interval.
- `LeaveCoordinator` coordinates, but delegates date semantics to `LeavePeriod` rather than duplicating them.
- A private list plus defensive read-only snapshots prevents a caller from bypassing coordinator validation; a `private` field alone would not suffice if an exposed getter returned the same mutable list.
- The initial coordinator is coupled to an in-memory collection; that is an acknowledged teaching boundary. A repository abstraction may be justified later for persistence, but adding it now would enlarge the design unnecessarily.

## 9. Integration of Israa's class-design proposal

Israa Fateh Qasim's initial Word draft proposed `Employee`, `LeavePeriod`, `LeaveRequest`, `LeaveCoordinator`, and two enums, `LeaveStatus` (`PENDING`, `APPROVED`, `REJECTED`) and `EmployeeCategory` (`STANDARD`, `SENIOR`). Her proposal also included `leaveBalanceDays`, `canAfford`, `deductBalance`, and `approve/reject`. These are meaningful ideas for the later full HR system, but they introduce an **approval lifecycle and leave-allowance rules** beyond our first read-only Sprint 1 enquiry.

**Shared team decision for this Milestone 1:** The four core classes in the diagram above are the scoped design. Stored fixture records are already approved. The initial `checkAvailability` is read-only and does not inspect or deduct a leave balance. The proposed statuses, employee categories, and balance methods are **deferred extensions**, not discarded work or implemented features. Add them to the UML and acceptance tests only when the team agrees the approval and allowance policies.

**Reconciled date rule:** Israa's March 10–12 draft treated both endpoints as included (three calendar days). This shared submission instead uses **start included, end excluded**, e.g. `[2027-01-10, 2027-01-12)` is **two days**, Jan 10 and Jan 11. Every example, wireframe and acceptance scenario follows that one rule. Under this model, adjacent dates do not conflict.

**Reconciled rejection rule:** For the baseline approved-only register, a rejected conflicting attempt returns `REJECTED_CONFLICT` and stores **no new record**. A future model with retained rejected and pending requests requires a separately specified lifecycle.

The team's initial UML concept helped identify responsibilities, protection of fields, and potential enum types; the final four-class UML has been narrowed to match the agreed milestone acceptance examples.

## 10. Proposed implementation and verification status

This is a **design document and simulated trace**. There are no claims that classes were compiled, code was refactored, or acceptance tests ran. The Markdown checks validate document structure only. Implementation and behavioural execution are future work.


---


# Deliverable 1.3 — Ordered backlog, story card and acceptance examples

## 1. Epics, user stories and enabling work

We use three **epics**, broad groups of related work:

1. **EP-01 Employee Setup:** Maintain trusted, fictional employee identities for the controlled application.
2. **EP-02 Leave Decisions:** Record approved leave, inspect availability, and later show or cancel records.
3. **EP-03 Engineering Quality:** Make the work reviewable and the milestone documents reproducible.

### Ordered Product Backlog (exactly six items)

| Priority | ID | Epic | Item / user outcome | Current support and dependencies | Why this order? |
|---:|---|---|---|---|---|
| 1 | **US-03** | EP-02 | As an HR officer, I want to check if one employee is available over a date period, **without changing records**, so I can make a safe decision. | **Proposed**, not implemented; a controlled seeded dataset can make it independent of a full booking UI. | Thin first vertical slice with inspectable input/result and no persistent state changes. |
| 2 | **EN-01** | EP-03 | Set up a repeatable Markdown/document integrity check and GitHub Actions gate. | No hosted run yet. | Makes the design package reproducible early; enabling work rather than a fabricated user story. |
| 3 | **US-01** | EP-01 | As an HR officer, I want to register a known employee ID and name so leave records refer to the right person. | Currently only fictitious sample IDs E01/E02; real registration deferred. | Controlled examples exist first; general employee entry comes after the proof-of-concept. |
| 4 | **US-02** | EP-02 | As an HR officer, I want to record a non-conflicting approved leave period so the register reflects the accepted absence. | A **designed** command and scenario trace exist, not executable booking code. | Builds full recording on the same date and conflict policy. |
| 5 | **US-04** | EP-02 | As an HR officer, I want to see an employee's approved leave history so I can review recorded absence periods. | Needs stored records. | Valuable read view after recording is established. |
| 6 | **US-05** | EP-02 | As an HR officer, I want to cancel an approved leave record so an employee can become available again. | Cancellation policy/statuses **not decided**; requires lifecycle decisions. | Deferred because it changes the definition of active leave and needs new acceptance rules. |

All six items are **candidate/planned work**, not completed features. Priority is a forecast and may change after feedback. The first slice uses seeded records specifically to avoid a dependency on completed US-01/US-02 interfaces.

## 2. INVEST check of the top user stories

INVEST = **Independent, Negotiable, Valuable, Estimable, Small, Testable**. We treat it as a thinking aid, not an automatic pass certificate.

| Story | Independent | Negotiable | Valuable | Estimable | Small | Testable |
|---|---|---|---|---|---|---|
| US-03 Availability enquiry | **Yes within a seeded fixture**, no record-creation UI needed | Output wording and UI control can vary | HR knows whether a period is free | Relative **3 pts, provisional** if no database/authentication | One employee, one period, one in-memory record set | AQ-01…AQ-05 cover positive, conflict, boundary and invalid state |
| US-01 Register employee | Yes for local controlled set | Form design and fields negotiable | Establishes employee identity | Relative **2 pts, provisional** | One employee ID and name | Valid ID accepted; blank/duplicate IDs rejected (future tests) |
| US-02 Record approved leave | Depends on known employee IDs and period rules; make dependencies explicit | Confirmation display negotiable | Creates usable leave register | Relative **5 pts, provisional** | One employee and one period | Accepted and overlapping request traces in domain model; executable checks future |

Points are **relative size**, not hours. Estimates are planning proposals, not measured productivity or a team agreement already made. The top story is intentionally bounded and tests do not need MySQL or GUI implementation.

## 3. Complete Story Card — Template C.2

### US-03: Inspect employee availability without changing leave records

#### Actor and value

As an **HR officer**, I want to check whether one employee is free of approved leave over a specified date period, so I can avoid conflicting approved leave entries without altering the HR records.

#### Scope

- One **known** fictional employee (`E01` or `E02`) and one calendar-date range per enquiry.
- The query inspects only approved leave records in one local, sequential simulated dataset.
- It returns `AVAILABLE`, `UNAVAILABLE`, `INVALID_PERIOD` or (for unknown IDs) `UNKNOWN_EMPLOYEE`.
- It **never creates, deletes, or modifies** leave records, even on failure.
- Excludes pending leave, real staffing coverage, authentication, database transactions, multiple employees in one request, and automatic approval.

#### Rules and assumptions

**Confirmed for this proposed domain model:** start date included, end date excluded; only overlaps for the **same employee** count; the enquiry is read-only; invalid periods are not accepted.

**Temporary assumptions:** sample IDs E01/E02 are known and fictional; all records in the fixture are approved/active; only one operator runs the demo; no persistence required.

**Needs later confirmation:** unknown IDs policy, pending-leave effects, weekends/holidays, actual implementation language.

#### Acceptance examples

- [AQ-01](#aq-01--empty-employee-leave-schedule) — empty record set => AVAILABLE, unchanged.
- [AQ-02](#aq-02--overlapping-leave-period) — overlap for same employee => UNAVAILABLE, unchanged.
- [AQ-03](#aq-03--adjacent-date-boundary) — start exactly at previous exclusive end => AVAILABLE, unchanged.
- [AQ-04](#aq-04--different-employee) — other employee on leave in same period => AVAILABLE for E01, unchanged.
- [AQ-05](#aq-05--invalid-period) — equal/reversed dates => INVALID_PERIOD, unchanged.

#### Current support

**None implemented.** Domain classes, contract and scenarios are described in the Milestone 1 design documents; there is no working query method or automated behavioural check yet.

#### Dependencies and questions

- A small seeded dataset can substitute for completed employee registration and leave booking work in this slice.
- Confirm whether all approved leave is treated as blocking availability in the target HR rules.
- Agree on the invalid-period response before coding (we propose a named result, not a silently created record).
- Reviewer checks that the query has **zero state effects**.

#### Estimate

**3 relative story points (provisional)** for the bounded enquiry and checks, assuming no database or sign-in. This is not a person-hour conversion. To be agreed with both team members.

#### Completion evidence

**Not started / design-only.** Required future evidence: runnable checks corresponding to AQ-01…AQ-05, before/after state comparisons, actual reviewer approval, integrated commit and hosted check URL. Milestone documentation validation is not behavioural-test evidence.

## 4. Five acceptance examples — Template C.3

The five examples use `E01 = Sara` and `E02 = Dalia`. Date periods are **`[start, end)`**, end excluded. In each example, the "state afterwards" includes both record count **and contents/IDs**; not merely the returned text.

### AQ-01 — Empty employee leave schedule

**Given** E01 is a known employee and the approved-leave record set is empty (`[]`).  
**When** the HR officer checks E01 for `[2027-01-10, 2027-01-12)`.  
**Then** the result is `AVAILABLE`.  
**State afterwards** remains `[]`, with zero records created, deleted or modified.  
**Evidence** Proposed future automated test `test_availability_empty`; not executed in Milestone 1.

### AQ-02 — Overlapping leave period

**Given** one approved record `LR001: E01 [2027-01-10, 2027-01-12)`.  
**When** the HR officer checks E01 for `[2027-01-11, 2027-01-13)`.  
**Then** the result is `UNAVAILABLE` because January 11 overlaps.  
**State afterwards** remains exactly `[LR001: E01 [2027-01-10, 2027-01-12)]`, one unchanged record.  
**Evidence** Proposed future automated test `test_availability_overlap`; not executed in Milestone 1.

### AQ-03 — Adjacent date boundary

**Given** one approved record `LR001: E01 [2027-01-10, 2027-01-12)`.  
**When** the HR officer checks E01 for `[2027-01-12, 2027-01-14)`.  
**Then** the result is `AVAILABLE`: January 12 is **not** included in the original period.  
**State afterwards** remains the original single `LR001`, unchanged.  
**Evidence** Proposed future automated test `test_availability_adjacent`; not executed in Milestone 1.

### AQ-04 — Different employee

**Given** one approved record `LR002: E02 [2027-01-10, 2027-01-12)`; E01 has no approved leave.  
**When** the HR officer checks **E01** for `[2027-01-10, 2027-01-12)`.  
**Then** the result is `AVAILABLE`, because E02's leave does not block E01.  
**State afterwards** remains exactly `[LR002: E02 [2027-01-10, 2027-01-12)]`, unchanged.  
**Evidence** Proposed future automated test `test_availability_other_employee`; not executed in Milestone 1.

### AQ-05 — Invalid period

**Given** one approved record `LR001: E01 [2027-01-10, 2027-01-12)`.  
**When** the HR officer checks E01 for `[2027-01-12, 2027-01-12)` (**equal**) or `[2027-01-13, 2027-01-12)` (**reversed**).  
**Then** each attempt returns a recognisable `INVALID_PERIOD` outcome, **not** AVAILABLE/UNAVAILABLE.  
**State afterwards** still contains exactly the original `LR001`, unchanged after each attempt.  
**Evidence** Proposed future automated tests `test_availability_equal_dates` and `test_availability_reversed_dates`; neither executed in Milestone 1.

## 5. Acceptance specifications vs definition of done

The examples above establish the behaviour for **US-03 only**. The shared Definition of Done in Deliverable 1.5 additionally requires review, documentation, integration, repeatable checks and a demonstrable result. Passing these five future tests alone would not prove that all HR features or production concerns work.


---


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

![Wireframe A: record a leave period](docs/figures/wireframe-a-request.png)

![Wireframe B: leave request result](docs/figures/wireframe-b-result.png)

![Wireframe C: read-only employee availability](docs/figures/wireframe-c-availability.png)

## 8. Readiness / completion evidence

All three wireframes are provided as tables, which the specification permits. The capacity arithmetic is consistent, but student availability remains **provisional until both members confirm it**. No GUI, actual Sprint 1 review, executable availability code or hosted test result is claimed here.


---


# Deliverable 1.5 — Team agreement, Definition of Done, Kanban and Git workflow

## 1. Definition of Done (DoD) — Appendix C.4

### Applies to

StaffFlow's reviewed **Milestone 1 design deliverables** now and, with executable tests added, its later integrated software increments. **Proposed DoD v0.1 for team confirmation.** It is a team agreement, not the lecturer's assessment rubric.

### Conditions (evidence-based)

1. The work item has a clear purpose, relevant scope and concrete acceptance examples (where applicable).
2. Dates, employee identity, state effects and other domain assumptions are consistent with the agreed class model.
3. The change is committed to Git; its diff contains one explainable purpose, and its links/Markdown render correctly.
4. The author has run `bash scripts/check.sh` successfully and recorded the outcome. Documentation checks do **not** count as software behaviour tests.
5. A **different team member** has reviewed the actual change and raised/resolved any blocking issue; the PR URL/comment/decision are recorded.
6. The reviewed changes are integrated into the shared repository, and the CI document gate has passed on the submitted revision (when the hosted workflow is enabled).
7. Important design decisions and known limitations are current; no claim is made for unimplemented behaviour.
8. Another member can reproduce the documented walkthrough or actual runnable demonstration (whichever exists at that milestone).

### Not covered

This DoD does **not** assert production readiness, authentication, payroll correctness, real database persistence, or code behaviour that has not been implemented and exercised. CI checks presence/structure only at Milestone 1 unless actual application checks are later added.

### Ready policy

A work item may enter Ready when: it names an actor/outcome, specifies a bounded scope, lists important success/failure examples, identifies dependencies, and has no blocking unanswered decision for this slice.

### Agreement and review

Both students should read and agree this policy before submission. Revisit at each iteration review when new automated tests or implementation steps are introduced. Names and GitHub links must reflect real activity.

## 2. Kanban team agreement — Appendix C.7

### Where things live

Requirements, stories, decisions and acceptance examples are stored under `docs/milestone-1/`. Review evidence is stored under `docs/review/`. Source code may be placed under `src/` later; no implemented source is asserted at Milestone 1. GitHub Issues or a shared board will represent the work items.

### Board and work-in-progress (WIP) policy

```mermaid
flowchart LR
    A[Backlog] --> B[Ready] --> C[Building] --> D[Review] --> E[Done]
```

| Column | Meaning | Entry / exit rule |
|---|---|---|
| **Backlog** | Candidate work not started | Ordered by value, risk, and prerequisite |
| **Ready** | Small enough, scope and examples agreed | Both students can explain expected result |
| **Building** | Drafting/design/implementation/checking | Change actively worked on; self-check before Review |
| **Review** | Peer inspecting diff and evidence | Review blocks acceptance if inconsistent |
| **Done** | Shared DoD satisfied | Merged, checked, review evidence recorded |

**Combined WIP limit: 2 items across Building + Review**, suitable for a two-student team. A blocked item **still counts** toward WIP; record the reason, owner and unblock action instead of hiding it in a separate uncounted column. Finish or unblock before pulling a third item.

### Branches, commits and peer review

- Proposed branch naming: `docs/vision-and-backlog`, `docs/uml-and-wireframes`, `docs/review-corrections`.
- Small, focused commits, such as `docs: add StaffFlow vision and scope` and `docs: add initial UML and invariants`.
- One author opens a PR to the shared main branch. The **other student** checks the diff against requirements, UML, specific acceptance examples, and known limitations.
- A **real review comment** states what was inspected, for example: *"I compared AQ-03 with the UML LeavePeriod boundary convention: Jan 12 is outside the first period; the query leaves LR001 unchanged."* This is an **illustrative example only**, not evidence the teammate has commented.
- If hosting does not enforce the check/review automatically, state this as a manually followed team policy; do not claim branch protection exists.

### Checks and gaps

- Author runs `bash scripts/check.sh` locally before review and again after correction; the CI workflow executes the same check on PR/push.
- `scripts/check.sh` checks required Markdown paths, headings, five acceptance scenarios, a Mermaid class diagram, three wireframes, and workflow configuration. It does **not** run tests against HR business logic.
- If GitHub Actions, a peer reviewer or evidence link is unavailable, record **"not yet available"** and the next action rather than asserting a passing run.

### Communication and conflict handling

- Preferred routine: short daily update with **completed, next and blocked** items on the board.
- Urgent domain ambiguity: annotate a question and ask the other student before silently choosing policy; if it changes required scope, consult Dr. Polla.
- Workload: Ruya Hashim Muhammad leads vision/backlog/acceptance/capacity; Israa Fateh Qasim leads UML/wireframes/repository; both inspect and understand the whole milestone.
- Changes to any date rule must update UML, story card, all five scenarios and wireframes in the same reviewed PR.

### When we revisit this agreement

Review at the end of each iteration and after the first real PR/CI run. Update the document with a focused commit and explanation, not by silently replacing historical claims.

## 3. Required Git repository setup and automated gate

Expected paths:

```text
StaffFlow-Milestone1/
├── README.md
├── RUYA-READ-ME-FIRST.md
├── docs/
│   ├── milestone-1/
│   │   ├── 01-vision-and-scope.md
│   │   ├── 02-initial-domain-model.md
│   │   ├── 03-backlog-and-acceptance.md
│   │   ├── 04-wireframes-and-plan.md
│   │   └── 05-team-agreements-and-dod.md
│   └── review/peer-review-evidence.md
├── scripts/
│   ├── check.sh
│   └── verify_docs.py
├── .github/
│   ├── pull_request_template.md
│   └── workflows/ci.yml
└── .gitignore
```

The script and `.github/workflows/ci.yml` are **included in this package**. Whether the workflow has run on a real hosted GitHub repository must be established by its actual run URL.

## 4. Pull-request review evidence — Appendix C.8

The PR description template is `.github/pull_request_template.md`. A complete review record **requires live evidence** and is tracked in `docs/review/peer-review-evidence.md`.

### What a reviewer must actually do

1. Open the PR diff and locate a design decision or potential inconsistency.
2. Check that `LeavePeriod` protects valid periods and that the query never mutates stored records; compare diagram, examples and wireframes.
3. Leave a substantive comment naming a file/section and a concrete observation.
4. Request a correction if needed; author responds; reviewer approves only after correction.
5. Record PR link, reviewer, outcome, commit and CI run link in the evidence record.

**Current status:** This package supplies a **review plan and template**, not a fabricated completed PR or check run.

## 5. Brief walkthrough plan

The two students should explain: (1) who the HR officer is, (2) why US-03 is a safe thin slice, (3) which class guards date validity, (4) which class prevents conflicts for the same employee, (5) why AQ-03 is available and AQ-02 is unavailable, (6) how the query avoids state changes, and (7) how actual Git review and CI evidence were collected. Both students should be able to answer follow-up questions.


---


# How Ruya and Israa's work was combined

**StaffFlow: An Object-Oriented Human Resources Management System**  
**Team:** Ruya Hashim Muhammad and Israa Fateh Qasim  
**Module:** SE506 — Milestone 1 (Sprint 0)

## What each student contributed

| Source of proposal | Incorporated content in this shared package |
|---|---|
| Ruya's working documents | Vision, scope, decision notes, prioritized backlog, INVEST story assessment, five acceptance examples, capacity proposal, team agreements and initial controlled model |
| Israa's Word draft (`StaffFlow_Milestone1.docx`) | Employee / LeavePeriod / LeaveRequest / LeaveCoordinator class responsibilities, encapsulation ideas, overlap scenarios, UML modelling approach, and the three screen designs |
| Shared reconciliation | One stable date convention, one first thin slice, the same fictional employee set, and consistent expected state changes |

## Why the drafts looked different

The drafts are about the **same HR management project**, but they explored different levels of feature complexity. Israa's version proposed a request workflow with approvals, rejections, categories, and leave balance deduction. Ruya's milestone plan chose the smallest first Sprint 1 slice: **read-only availability enquiry**. Both belong to StaffFlow, but the broader workflow comes **later**.

## Agreed rules for this submission

1. **Date ranges use `[start, end)`**: include the first date, exclude the last date. `[2027-01-10, 2027-01-12)` covers two days: Jan 10 and Jan 11.
2. **Availability checks are read-only**: no record, ID, or leave balance can change during an enquiry.
3. **Approved leave for the same employee blocks overlapping periods**; another employee's leave does not block it.
4. **Recording a conflicting approved leave period fails without storing a new record.** A future request-tracking workflow can separately store rejected requests.
5. **Approval statuses, senior/standard categories, and leave balances** from Israa's initial design are documented as future extensions and are not claimed as currently implemented.
6. The example dates and employee IDs are fictional. Wireframes and UML are designs, not a functioning application.

## What changed from Israa's draft

| Draft idea | Unified treatment | Reason |
|---|---|---|
| March 10–12 counts as 3 calendar days | January 10–12 covers 2 days `[start, end)` | Boundary rule must match AQ-03 adjacency acceptance example |
| Leave balance deducted on approval | Deferred until an allowance/holiday policy is agreed | Outside the first read-only enquiry |
| `PENDING`, `APPROVED`, `REJECTED` stored lifecycle | Proposed later extension | Current in-memory fixture contains approved leave only |
| `EmployeeCategory` enum | Proposed later extension | Category does not change date overlap checking |
| Sketches of request, result, availability | Updated and included as images in `docs/figures` | Retains screen-design contribution while aligning dates and behavior |
| Java implementation hints | Design examples, not runnable Java | Later implementation language (Java vs Python) needs instructor confirmation |

## Submission and evidence status

This combined package is **prepared for team review and GitHub upload**, not proof that the review or upload occurred. Students must still commit it to an actual repository, perform a real teammate PR review, verify the workflow result, and submit according to the Moodle instructions. Do not leave placeholders presented as actual GitHub evidence.
