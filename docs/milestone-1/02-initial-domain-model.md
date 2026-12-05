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

![Unified StaffFlow domain class diagram](../figures/unified-uml.png)

The following Mermaid model is the editable source for the same scoped class design.

```mermaid
classDiagram
    direction LR
    class Employee {
      -String employeeId
      -String fullName
      +getId() String
      +getName() String
    }
    class LeavePeriod {
      -LocalDate startInclusive
      -LocalDate endExclusive
      +overlaps(other: LeavePeriod) boolean
      +getStart() LocalDate
      +getEndExclusive() LocalDate
    }
    class LeaveRequest {
      -String requestId
      -String employeeId
      -LeavePeriod period
      +getId() String
      +getPeriod() LeavePeriod
    }
    class LeaveCoordinator {
      -List~Employee~ employees
      -List~LeaveRequest~ approvedLeave
      +recordApprovedLeave(employeeId: String, start: LocalDate, end: LocalDate) RequestResult
      +checkAvailability(employeeId: String, start: LocalDate, end: LocalDate) AvailabilityResult
      +snapshot() List~LeaveRequest~
    }
    LeaveCoordinator "1" --> "0..*" Employee : knows
    LeaveCoordinator "1" --> "0..*" LeaveRequest : stores
    LeaveRequest "0..*" --> "1" LeavePeriod : refers to
    LeaveRequest "0..*" --> "1" Employee : for
```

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
