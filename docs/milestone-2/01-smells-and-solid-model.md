# Deliverable 2.1 — Code-smell diagnosis and SRP / OCP / LSP design model

**Project:** StaffFlow: An Object-Oriented Human Resources Management System  
**Course:** SE506, Milestone 2 (Sprint 1)  
**Team:** Ruya Hashim Muhammad and Israa Fateh Qasim  
**Status:** Proposed design and simulated refactoring; **no Java program or executed refactoring is claimed**.

## 1. Controlled MVP and relationship to Milestone 1

Milestone 1 defined fictional employees `E01` (Sara) and `E02` (Dalia), immutable approved leave records and a read-only availability query. Its four-class model (`Employee`, `LeavePeriod`, `LeaveRequest`, `LeaveCoordinator`) is the **starting design**. The Sprint 1 MVP specification adds a bounded *record approved leave* operation to the existing *check availability* query, plus a demonstration-only, category-specific maximum duration rule. The date convention stays **[startInclusive, endExclusive)**. `E01` and `E02` remain fictional. There is **no real HR policy, login, payroll, MySQL persistence or running UI** in this milestone.

**Temporary demo rules (assumptions, not company regulations):** `STANDARD` employees may request at most **2 calendar days** and `SENIOR` employees at most **4 calendar days** per single approved leave record. An accepted recording starts **today or later** according to an injected clock. Date duration = `endExclusive - startInclusive` in whole days. Only existing **approved leave for the same employee** blocks availability. The enquiry is always read-only and does not enforce the record-creation date or duration policy. Ruya reports that both students confirmed these fictional 2-day/4-day limits for this example. This is team agreement on a teaching fixture, not evidence of a real company leave policy or lecturer approval of the feature scope.

## 2. Four change pressures (why the coordinator would need editing)

| ID | Change pressure | Concrete StaffFlow example | Why a one-class design is risky |
|---|---|---|---|
| CP-01 | HR eligibility policy changes | `SENIOR` has a different per-request duration limit from `STANDARD` | Editing the coordinator's `if` chain for each category can break unrelated cases |
| CP-02 | Storage technology changes | Replace an in-memory list with MySQL later | Hard-coded list operations spread storage changes across business rules |
| CP-03 | Notification provider changes | Replace a console notification with email later | A service-integrated coordinator must change for formatting/delivery |
| CP-04 | Current-date / calendar rules change | Reject retroactive recording; test with fixed dates | Direct calls to system time make behaviour nondeterministic in tests |
| CP-05 | UI wording and result presentation change | Translate `REJECTED_CONFLICT` for an Arabic GUI | Formatting inside the coordinator couples user presentation to domain decisions |

## 3. Four distinct structural code smells in a hypothetical starter

**Evidence limitation:** StaffFlow did not receive actual starter source code for an HR coordinator. The following is a deliberately unsafe **constructed before-design**, not code that the team claims to have executed or measured.

| Smell | Example in hypothetical `HRManager` | Consequence | Target remedy |
|---|---|---|---|
| **God Class / low cohesion** | One class validates periods, applies category limits, stores leave, reads system time and sends notifications | Small changes ripple through unrelated responsibilities | Keep `LeaveCoordinator` for orchestration; delegate rules, storage, clock and notifications |
| **Long Method** | `recordApprovedLeave()` contains all conditions plus printing, list updates and notification calls | Hard to isolate failing branches and test edge cases | Short, ordered orchestration with named collaborators |
| **Divergent Change** | Category limits, storage schema and email-provider edits all change the same class | Independently changing concerns collide in one file | Extract `LeavePolicy`, `LeaveStore`, `NotificationSender` and `Clock` |
| **Primitive Obsession** | Start/end handled as two loose strings, category as arbitrary text, status as console output | Allows invalid periods and inconsistent boundary interpretation | Use validated `LeavePeriod`, `EmployeeCategory` and typed results |
| **Inappropriate Intimacy / exposed collection** | A caller edits `manager.approvedLeave` directly | Bypasses conflict invariant | Private storage behind narrow read/save operations |

## 4. Before UML — intentionally over-coupled coordinator

```mermaid
classDiagram
    direction LR
    class HRManager {
      +List approvedLeave
      +String category
      +recordApprovedLeave(employeeId, start, end) String
      +checkAvailability(employeeId, start, end) String
      +emailResult(message) void
      +currentDate() LocalDate
    }
    class Employee {
      +String employeeId
      +String category
    }
    class LeaveRequest {
      +String employeeId
      +String start
      +String end
    }
    HRManager --> Employee : looks up
    HRManager --> LeaveRequest : mutates raw list
```

**Diagnosis:** There is no validated period object, no storage boundary, no notification or time seam, and no policy abstraction. Tests must set system time or mutate exposed fields, making rejection-state checks unreliable.

## 5. After UML — refactored MVP (interfaces and composition)

```mermaid
classDiagram
    direction LR
    class LeaveCoordinator {
      -LeaveStore store
      -Clock clock
      -NotificationSender notifier
      -Map policiesByCategory
      +checkAvailability(employeeId, start, end) AvailabilityResult
      +recordApprovedLeave(employeeId, start, end) RecordResult
    }
    class Employee {
      -String employeeId
      -EmployeeCategory category
      +getId() String
      +getCategory() EmployeeCategory
    }
    class LeavePeriod {
      -LocalDate startInclusive
      -LocalDate endExclusive
      +days() int
      +overlaps(other: LeavePeriod) boolean
    }
    class LeaveRequest {
      -String requestId
      -String employeeId
      -LeavePeriod period
    }
    class LeavePolicy {
      <<interface>>
      +evaluate(period: LeavePeriod, today: LocalDate) PolicyVerdict
    }
    class StandardLeavePolicy {
      +evaluate(period: LeavePeriod, today: LocalDate) PolicyVerdict
    }
    class SeniorLeavePolicy {
      +evaluate(period: LeavePeriod, today: LocalDate) PolicyVerdict
    }
    class LeaveStore {
      <<interface>>
      +listApproved(employeeId: String) List~LeaveRequest~
      +saveApproved(request: LeaveRequest) void
    }
    class Clock {
      <<interface>>
      +today() LocalDate
    }
    class NotificationSender {
      <<interface>>
      +send(leaveNotice: LeaveNotice) void
    }
    LeavePolicy <|.. StandardLeavePolicy
    LeavePolicy <|.. SeniorLeavePolicy
    LeaveCoordinator --> LeaveStore : injected
    LeaveCoordinator --> Clock : injected
    LeaveCoordinator --> NotificationSender : injected
    LeaveCoordinator --> LeavePolicy : selected by category
    LeaveCoordinator --> Employee : known fixture
    LeaveCoordinator --> LeavePeriod : creates valid range
    LeaveStore --> LeaveRequest : stores approved records
    LeaveRequest --> LeavePeriod : refers to
```

**Notation:** `+` public, `-` private, dotted triangle `..|>` realizes an interface. The after-model retains Milestone 1's identity/period invariants; dependencies now point to client-needed interfaces rather than concrete providers. The coordinator does **not** inherit from the policy.

## 6. Responsibility allocation — SRP and OCP

| Responsibility | Before | After | Independent change reason |
|---|---|---|---|
| Validate period shape, calculate duration, compare overlaps | `HRManager` | `LeavePeriod` | Boundary convention |
| Check known employee, orchestration, conflict protection | `HRManager` | `LeaveCoordinator` | Use-case flow |
| Decide per-request category eligibility | `HRManager` category `if/else` | `LeavePolicy` interface; `StandardLeavePolicy`, `SeniorLeavePolicy` | Change in category rules |
| Store/retrieve approved records | `HRManager` mutable list | `LeaveStore` abstraction | Storage provider |
| Obtain today's calendar date | `HRManager` direct system call | Injected `Clock` | Time source and deterministic testing |
| Send one post-commit notice | `HRManager` prints/emails | Injected `NotificationSender` | Delivery provider |
| Display wording | `HRManager` | Future UI presenter, outside MVP core | Language/UI changes |

**SRP:** Each component has one primary reason to change. **OCP:** A future `ContractLeavePolicy` can implement `LeavePolicy` and be registered at the composition root without altering the coordinator's policy algorithm. Adding the new policy to the mapping is expected configuration, not a rewrite of the coordinator.

**Intentional stopping point:** We create two concrete category policies and three infrastructural boundaries, **not** a generic policy language, rule engine, plugin architecture, cloud messaging bus or premature payroll hierarchy. There is no evidence those larger abstractions are needed.

## 7. Behavioural contract — `LeavePolicy.evaluate` (LSP)

**Signature:** `evaluate(period: LeavePeriod, today: LocalDate) -> PolicyVerdict`, with immutable return type `{allowed: boolean, reason: ALLOWED | PAST_START | MAX_DAYS}`.

**Preconditions (same for every implementation):** `period` is a non-null, already-valid `LeavePeriod` with `startInclusive < endExclusive`; `today` is a non-null calendar date. The caller selects a registered policy for a known category. Policies must not require extra hidden context or mutable system state.

**Postconditions:** Exactly one `PolicyVerdict` is returned; no storage or notification method is invoked; no input object is mutated; a period beginning before `today` returns `DENY(PAST_START)`; otherwise a category policy returns `DENY(MAX_DAYS)` iff the duration exceeds its configured demonstration cap, or `ALLOW` within cap. A business-rule denial is a **normal result**, not an unexpected exception.

**Invariants:** `[start, end)` semantics remain unchanged; decision is deterministic for same period and today; policy evaluation has zero side effects; all subtypes honor the same result type and reason meanings.

**Concrete LSP violation:** A badly designed `SeniorLeavePolicy` might throw `IllegalStateException` for a five-day request, while clients expect any valid period to produce a verdict. This strengthens the effective precondition and breaks substitutability. **Correction:** It returns `DENY(MAX_DAYS)` just like `StandardLeavePolicy` does for excess duration, with the senior cap set to 4 days. Another invalid implementation would save leave as part of `evaluate` (side-effect violation).

**Safe usage:** `LeaveCoordinator` calls `policy.evaluate(period, clock.today())` for either subtype without inspecting class names. Both types accept valid input, return the same contract and never change the store. Unknown categories return an explicit `UNSUPPORTED_CATEGORY` from the coordinator before policy invocation; no silent default grants leave.

## 8. Core recording/query behavioural contract (cross-check)

- `checkAvailability(E01, period)` returns `AVAILABLE`, `UNAVAILABLE`, `INVALID_PERIOD` or `UNKNOWN_EMPLOYEE`; **always zero writes and zero notifications**. `UNAVAILABLE` requires overlapping **approved leave of E01**, never E02.
- `recordApprovedLeave` validates employee, period, non-past start and category cap, then checks overlap, then saves **one** new approved record and notifies once. Invalid, unknown, over-cap, past and overlapping requests save **zero** records and notify **zero** times.
- On successful store save but failing notification, record **remains stored**; caller gets `CONFIRMED_NOTIFICATION_FAILED` with the saved request ID. No hidden retries. Exact failure policy and seams are specified in Deliverable 2.2.
- All behaviour above is **specified for a simulated MVP**, not asserted as compiled/executed code or a production HR policy.

## 9. Review questions for actual team PR review

A reviewer should inspect the before/after UML and identify whether each change pressure maps to a separate responsibility, whether the LSP policy interface rejects via results rather than subtype-specific exceptions, and whether query state remains immutable. Record the actual PR URL, comment and review decision in Deliverable 2.4; do not count this checklist as evidence of a performed review.
