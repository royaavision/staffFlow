# Deliverable 2.2 — Interface segregation, dependency inversion and composition root

**StaffFlow MVP scope:** HR officer checking one employee's availability and recording approved leave in a fictional, sequential in-memory example. **Design/pseudocode only — not executed Java.** Relates to Milestone 1's `LeaveCoordinator`, `LeavePeriod` and `[start,end)` model and Milestone 2's `LeavePolicy` model.

## 1. ISP/DIP — three client-owned narrow interfaces

These interfaces belong conceptually to StaffFlow's application/domain boundary, **not** to infrastructure-provider packages. Concrete providers implement them without making the coordinator depend directly on `SystemClock`, `EmailSender` or `MySQLRepository`.

| Collaborating boundary | Narrow client-owned contract | Coordinator uses it for | Side-effect expectations |
|---|---|---|---|
| **Notification/Audit Output** | `NotificationSender.send(LeaveNotice notice): void` | After confirmed store save, send one notice containing request ID, employee ID and `[start,end)` | One call on success; zero calls on rejection; declared `NotificationFailure` on failure |
| **Time Source** | `Clock.today(): LocalDate` | Determine whether a new approved leave begins in the past | Read-only and deterministic for injected fixed clock |
| **State Storage** | `LeaveStore.listApproved(employeeId): List<LeaveRequest>` and `LeaveStore.saveApproved(request): void` | Read immutable approved snapshots and persist one confirmed record | Reads don't write; save succeeds atomically for this single-process model or declares `StorageFailure` |

The `listApproved` result is a **defensive immutable snapshot**; the caller cannot mutate the stored collection. Record identity is stable. The store does not decide employee category or date eligibility. The clock does not know about repository state. The notification sender does not approve leave.

## 2. Contrast with a bad fat interface (ISP)

**Bad:** A single `HRPlatformGateway` interface requires `sendEmail()`, `calculatePayroll()`, `exportAuditCSV()`, `connectMySQL()`, `readApprovedLeave()`, `writeLeave()`, `today()`, `lookupTaxRate()` and `generatePayslip()`. The leave coordinator uses only four of these but is forced to depend on the others. A fake repository for a unit test would need unused payroll/email methods.

**Improved:** Separate `NotificationSender`, `Clock` and `LeaveStore` above. `LeaveCoordinator` depends only on operations it calls; a `FixedClock`, `InMemoryLeaveStore` and `RecordingNotificationSpy` are straightforward test doubles. This is **Interface Segregation (ISP)** and **Dependency Inversion (DIP)**, not merely smaller classes.

## 3. Exact outcomes and notification failure policy

**Ordering for `recordApprovedLeave`:** validate known employee -> construct valid `LeavePeriod` -> check `clock.today()` and applicable policy -> inspect same-employee overlaps through store -> create unique ID -> save approved record -> invoke notifier **once** -> return result.

| Situation | Stored state afterward | Notification calls | Returned outcome |
|---|---|---:|---|
| Unknown employee, invalid period, past start, over category max, or overlap | Exactly original snapshot; zero new records | 0 | `UNKNOWN_EMPLOYEE`, `INVALID_PERIOD`, `REJECTED_PAST_DATE`, `REJECTED_POLICY`, or `REJECTED_CONFLICT` |
| Known employee with an unregistered category policy | Exactly original snapshot; zero new records | 0 | `UNSUPPORTED_CATEGORY`; no default policy is selected |
| Valid and available, save succeeds, notification succeeds | Exactly one new approved record with unique ID | 1 with expected payload | `CONFIRMED(requestId)` |
| Valid and available, save succeeds, notification throws declared `NotificationFailure` | **Record remains approved and stored**; no rollback | **Exactly 1 attempt**, no hidden retry | `CONFIRMED_NOTIFICATION_FAILED(requestId)` |
| Store save throws `StorageFailure` | No new approved record (fixture's atomic-save assumption) | 0 | `STORAGE_FAILED`, no confirmation ID issued to caller |

**Why no rollback on notification failure?** The storage write is already confirmed; undoing an HR decision because a message failed would create surprising state changes. The caller must see both truths: leave recorded; message failed. This is **specified partial failure**, not a claim of a production transaction or eventual-delivery queue. Any future retry is a **separate explicit operation**, outside Sprint 1. No automatic retries, hidden background processing or duplicate sends are assumed.

**Read-only query:** `checkAvailability` calls `listApproved` and, if needed, period overlap logic only. It never calls `saveApproved` or `send`. This must hold on success, conflict, invalid period and unknown employee.

## 4. Composition root — one place wires all implementations

The **composition root** is the application's startup/assembly location. It owns construction, not business policy. Constructor injection makes dependencies explicit. Ruya reports both students confirmed the mapping `STANDARD -> StandardLeavePolicy(2)` and `SENIOR -> SeniorLeavePolicy(4)` as a **fictional demonstration fixture**, not formal company policy.

```mermaid
flowchart TD
  CR[StaffFlowBootstrap / Composition Root]
  DI[Employee fixture E01 STANDARD, E02 SENIOR]
  POL[Policy map STANDARD to StandardLeavePolicy 2d; SENIOR to SeniorLeavePolicy 4d]
  STORE[InMemoryLeaveStore]
  CLOCK[FixedClock 2027-01-09 for tests; SystemClock for later deployment]
  NOTIFY[RecordingNotificationSpy for tests; ConsoleNotificationSender for proposed demo]
  CORE[LeaveCoordinator]
  CR --> DI
  CR --> POL
  CR --> STORE
  CR --> CLOCK
  CR --> NOTIFY
  DI --> CORE
  POL --> CORE
  STORE --> CORE
  CLOCK --> CORE
  NOTIFY --> CORE
```

### Pseudocode composition listing (not executable Java)

```text
function buildTestStaffFlow():
    employees = immutableMap(
        "E01" -> Employee("E01", STANDARD),
        "E02" -> Employee("E02", SENIOR))
    policies = immutableMap(
        STANDARD -> StandardLeavePolicy(maxDays=2),
        SENIOR -> SeniorLeavePolicy(maxDays=4))
    store = InMemoryLeaveStore(seedApprovedRecords=[])
    clock = FixedClock(today=2027-01-09)
    notifications = RecordingNotificationSpy()
    coordinator = new LeaveCoordinator(
        employees=employees,
        policyByCategory=policies,
        store=store, clock=clock, notificationSender=notifications)
    return (coordinator, store, clock, notifications)
```

All collaborators are constructor-injected once; the coordinator does **not** instantiate a concrete repository, call system time directly or configure an email provider. A production composition root could choose different implementations without changing the coordinator's source.

## 5. Boundaries, policy and substitutability

`LeavePolicy.evaluate(period,today)` guarantees a pure verdict according to Deliverable 2.1. The coordinator is permitted to swap policies without changing its error handling. `LeaveStore.saveApproved` is responsible for atomicity within our one-process in-memory fixture only. A future multi-user MySQL system must separately address races, transactions and database constraints; successful simulation does **not** prove concurrent safety.

`LeaveNotice` contains `{requestId, employeeId, startInclusive, endExclusive, event=APPROVED_LEAVE_RECORDED}`. Notification tests verify this exact payload and call count. Unapproved requests never produce such a notice.

## 6. Proposed review focus

For a real PR, ask the teammate to verify all three interfaces are narrow, that the after-UML classes agree with this wiring list, and that partial failure is not misreported as a rejected leave request. Record substantive feedback and any correction in the separate Sprint 1 review evidence. A planned reviewer checklist is **not** a completed review.
