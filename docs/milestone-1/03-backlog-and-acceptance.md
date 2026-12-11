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


## Clarification: Leave Availability Results

- AVAILABLE: The employee has no approved leave overlapping the requested dates. This does not automatically approve a new request.
- UNAVAILABLE: The employee already has approved leave overlapping at least one of the requested dates.
- INVALID_PERIOD: The end date is not later than the start date.

Important rule: Checking availability must never create, delete, or change an employee's leave records.

Date example: Existing leave from January 10 to January 12 (end excluded) does not overlap a new period starting January 12.
