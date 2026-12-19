# Deliverable 2.3 — Simulated TDD, AAA test suite and test-double contracts

**Status:** Test-first behavioural **specification**. Red/Green/Refactor stages below are **simulated** to meet the programming-optional brief. No automated JUnit run, tested Java code or executed runtime has been produced or claimed here.

## 1. System under test, fixed fixture and contract vocabulary

**System under test:** `LeaveCoordinator`, depending on `LeavePolicy`, `LeaveStore`, `Clock` and `NotificationSender` (Deliverables 2.1–2.2). A fixture contains fictional `E01` (`STANDARD`, 2-day maximum) and `E02` (`SENIOR`, 4-day maximum). These are *temporary demonstration limits*, not institutional or legal leave policy. For recording tests, `Clock.today()` returns **2027-01-09** unless otherwise stated.

**Dates:** `[startInclusive, endExclusive)`; Jan 10–Jan 12 means Jan 10 and Jan 11. Valid `start < end`. Overlap means `new.start < existing.end AND existing.start < new.end` **for the same employee**. An enquiry is read-only. A record-creation attempt must start on or after the injected date. A successful creation saves exactly one approved record and calls the notifier once; rejection saves none and calls it zero times. A notification failure **after successful storage** retains the record and yields `CONFIRMED_NOTIFICATION_FAILED`.

**Repeatable assertion method:** Capture `before = store.deepImmutableSnapshot()`. On any enquiry or rejected creation, assert `after == before` for **count, IDs, employee IDs, all dates and status**; not just array length. Record-generation counters are unchanged on rejection. Check spy call counts and payloads as applicable.

## 2. Simulated Red–Green–Refactor episode 1 — adjacent dates / read-only query

**Story:** US-03 availability without mutation. **Initial data:** `LR001: E01 [2027-01-10, 2027-01-12)`.

| Stage | Test-first reasoning and proposed change | Evidence/status |
|---|---|---|
| **RED — define a failing expectation** | Proposed `test_query_adjacent_boundary_is_available`: Arrange the existing `LR001` and take a deep snapshot. Act: query E01 for `[2027-01-12, 2027-01-14)`. Assert `AVAILABLE`, original snapshot unchanged, zero `saveApproved` and `send` calls. A deliberately wrong algorithm using `new.start <= existing.end` would **fail this specification**. | **Hypothetical red**, not an executed failing test |
| **GREEN — minimal correction** | Define overlap precisely as `a.start < b.end && b.start < a.end` for valid half-open periods. Query only `listApproved(E01)` and return result without writes. This meets the adjacent-period expectation on paper. | **Hypothetical green**, not executed |
| **REFACTOR — preserve behaviour** | Move the comparison to `LeavePeriod.overlaps(other)`. All callers use the same period semantics; no UI or repository manipulates raw end dates. Preserve the same AAA assertions. | Proposed design cleanup; behavioural re-run still needed if code is written |

## 3. Simulated Red–Green–Refactor episode 2 — clock-controlled past-date rule

**Story:** US-02 record one approved leave period safely. **Fixture:** `FixedClock(today=2027-01-09)`, E01 `STANDARD`, empty store.

| Stage | Test-first reasoning and proposed change | Evidence/status |
|---|---|---|
| **RED — define a failing expectation** | Proposed `test_past_start_rejected`: Arrange E01, empty store and fixed clock Jan 9. Act: attempt `[2027-01-08, 2027-01-10)`. Assert `REJECTED_PAST_DATE`, empty store unchanged, zero notification sends. A coordinator without date check would incorrectly confirm and save. | Hypothetical red, not executed |
| **GREEN — minimal correction** | Inject `Clock`; before storage, call `clock.today()` and let `LeavePolicy.evaluate` return `DENY(PAST_START)` for start before the fixed date. Convert to `REJECTED_PAST_DATE` without saving. | Hypothetical green, not executed |
| **REFACTOR — preserve behaviour** | Relocate time acquisition to the narrow `Clock` interface and keep policy evaluation pure. Replace direct `LocalDate.now()` calls with injection; rerun (if implemented) all past/today/future cases to guard against regressions. | Proposed refactor; no program/test run claimed |

## 4. Arrange–Act–Assert (AAA) specification table — 20 scenarios

All cases are **specifications, not test execution results**. `S0` means unchanged complete store snapshot; `+LR` means exactly one new approved record, otherwise identical pre-existing records. `N=0/1` denotes calls to the injected notification spy. `E01 = STANDARD (max 2 days)`, `E02 = SENIOR (max 4 days)`. `clock = 2027-01-09` in record cases unless overridden. Seeded `LR001` means `E01 [2027-01-10, 2027-01-12)`; `LR002` means `E02 [2027-01-10, 2027-01-12)`.

| ID | Arrange (known input/store/double) | Act | Assert (exact result + state / interactions) |
|---|---|---|---|
| **T01** | E01 known; empty store `S0` | Query E01 `[Jan10, Jan12)` | `AVAILABLE`; store `S0`; `save=0`, `N=0` |
| **T02** | `LR001` stored; snapshot `S0` | Query E01 `[Jan11, Jan13)` | `UNAVAILABLE`; still exactly `LR001`; `save=0`, `N=0` |
| **T03** | `LR001` stored; snapshot `S0` | Query E01 `[Jan12, Jan14)` | `AVAILABLE` (adjacent); `S0`; `save=0`, `N=0` |
| **T04** | Only `LR002` stored; snapshot `S0` | Query E01 `[Jan10, Jan12)` | `AVAILABLE`; E02 leave does not block E01; `S0`; `N=0` |
| **T05** | `LR001` stored; snapshot `S0` | Query E01 `[Jan12, Jan12)` | `INVALID_PERIOD`; `S0`; `N=0` |
| **T06** | `LR001` stored; snapshot `S0` | Query E01 `[Jan13, Jan12)` | `INVALID_PERIOD`; `S0`; `N=0` |
| **T07** | E99 absent; snapshot `S0` | Query E99 `[Jan10, Jan12)` | `UNKNOWN_EMPLOYEE`; `S0`; no writes/notices |
| **T08** | E01, empty store; fixed clock Jan9; spy | Record E01 `[Jan10, Jan12)` | `CONFIRMED(id)`; exactly `+LR`; `save=1`, `N=1`; exact notice contains E01, id and `[Jan10,Jan12)` |
| **T09** | `LR001` exists; snapshot `S0`; spy | Record E01 `[Jan11, Jan13)` | `REJECTED_CONFLICT`; `S0`; `save=0`, `N=0`; no allocated ID |
| **T10** | `LR001` exists; snapshot `S0`; spy | Record E01 `[Jan12, Jan14)` | `CONFIRMED(id)`; `LR001` plus one adjacent nonconflicting record; `N=1` |
| **T11** | E01 STANDARD max 2; empty store | Record E01 `[Jan10, Jan12)` (exactly 2 days) | `CONFIRMED(id)`; +1 record; `N=1` |
| **T12** | E01 STANDARD max 2; `S0` | Record E01 `[Jan10, Jan13)` (3 days = max+1) | `REJECTED_POLICY`; `S0`; `N=0` |
| **T13** | E02 SENIOR max 4; empty store | Record E02 `[Jan10, Jan14)` (exactly 4 days) | `CONFIRMED(id)`; +1 record; `N=1` |
| **T14** | E02 SENIOR max 4; `S0` | Record E02 `[Jan10, Jan15)` (5 days = max+1) | `REJECTED_POLICY`; `S0`; `N=0` |
| **T15** | E01 known; empty store; fixed clock Jan9 | Record E01 `[Jan08, Jan10)` | `REJECTED_PAST_DATE`; `S0`; `save=0`, `N=0` |
| **T16** | E01 known; empty store; fixed clock Jan9 | Record E01 `[Jan09, Jan11)` | `CONFIRMED(id)` (today allowed); +1 record; `N=1` |
| **T17** | E01, empty store; failing notification double; fixed clock Jan9 | Record E01 `[Jan10, Jan12)` | `CONFIRMED_NOTIFICATION_FAILED(id)`; +1 stored record; exactly **one attempted send**; no rollback or retry |
| **T18** | E01, empty store; spy; deliberately failing atomic store fake | Record E01 `[Jan10, Jan12)` | `STORAGE_FAILED`; `S0`; `N=0`; no confirmation ID returned |
| *T19* | LR001 stored for E01 [Jan10, Jan12); snapshot S0 | Query E01 [Jan10, Jan11) | UNAVAILABLE because the requested period is inside the existing leave; store S0; save=0, N=0 |
| **T20** | E01 known as STANDARD; test policy map has no STANDARD entry; empty store `S0`; fixed clock Jan9; notification spy | Record E01 `[Jan10, Jan12)` | `UNSUPPORTED_CATEGORY`; `S0` including unchanged ID counter; `save=0`, `N=0`; no new request ID |

**Additional off-by-one mutations targeted:** T03 detects incorrect inclusive-end overlap (`<=` instead of `<`), T11–T14 detect `>= max` mistaken rejection, T15–T16 detect `start <= today` mistaken rejection. T05–T06 guard invalid construction. T20 checks a missing category-policy registration. T01–T07 and T09/T12/T14/T15/T18/T19/T20 assert full non-mutation, not only text output.

## 5. Test double specification — dummy, stub, fake, spy/mock and fault

| Double kind | Contract/fixture | Used by | What it proves / does not prove |
|---|---|---|---|
| **Dummy** | `UnusedAuditContext` placeholder never called in the selected operation | Optional constructor exercise only; **not required for production coordinator** | Shows unused dependency can be represented without behaviour; should be eliminated if it makes the design fat |
| **Stub** | `FixedClock.today()` returns `2027-01-09` consistently; optional stub `LeavePolicy` returns a chosen `PolicyVerdict` for coordinator-only isolation | T08–T18, T20, episode 2 | Makes date and policy deterministic; not evidence real calendar integration works |
| **Fake** | `InMemoryLeaveStore` keeps immutable record snapshots; `saveApproved` inserts exactly one record or fails atomically in a test variant | T01–T20 | Tests orchestration and in-memory invariants; does not prove MySQL transactions or concurrency |
| **Spy / Mock** | `RecordingNotificationSpy` stores send count and immutable copied `LeaveNotice` payloads | T01–T16, T18–T20 | Success means exactly one correct payload and rejected requests exactly zero calls; no real email delivered |
| **Fault Double** | `FailingNotificationSender` records one attempted call then throws a declared `NotificationFailure` | T17 | Verifies stored approval survives a notification failure and the caller is informed; no silent retry |
| **Fault Double — storage** | `FailingAtomicLeaveStore` refuses `saveApproved` without changing records, throws `StorageFailure` | T18 | Verifies no notification/confirmation after save failure in the controlled fixture |

### Exact spy/mock expectations

- On T08 or any confirmed accepted record with successful send: `send` called **once**, with `LeaveNotice(event=APPROVED_LEAVE_RECORDED, employeeId=E01, requestId=returnedId, startInclusive=2027-01-10, endExclusive=2027-01-12)` for T08.
- On T02, T05, T09, T12, T14, T15, T18, T19 and T20: `send` called **zero** times.
- On T17: `send` called **once attempted**, then throws; saved `LeaveRequest` still exists; outcome is `CONFIRMED_NOTIFICATION_FAILED(id)`, not `REJECTED_*`.
- Reset fakes/spies per test to avoid order dependence; do not share mutable fixture between cases.

## 6. Test implementation mapping (optional extension, NOT included)

Were Java 17 / JUnit 5 used later, each row would become a named `@Test` with `// Arrange`, `// Act`, and `// Assert`, using an in-memory fake store and fixed clock rather than the wall clock. Mockito could verify exact notification calls or a handwritten spy could record them. **Milestone 2 allows the table and simulated Red–Green–Refactor episodes without implementing these tests.** Do not report these as 20 passing software tests.

## 7. What a real peer reviewer should check

For a genuine Sprint 1 PR review, ask the teammate to identify (1) a boundary case the suite might miss, (2) an inconsistent expected state, and (3) whether all test-double kinds actually test a needed boundary. The reviewer should leave a concrete comment on a real PR, the author should improve the spec where appropriate, and approval should be submitted only after inspection. Links and decisions go in Deliverable 2.4; this instruction is not fabricated review evidence.
