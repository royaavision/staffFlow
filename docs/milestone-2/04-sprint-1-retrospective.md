# Deliverable 2.4 — Sprint 1 review, pull-request evidence and retrospective

**Team:** Ruya Hashim Muhammad and Israa Fateh Qasim.  
**Evidence status:** The **Milestone 1** peer-reviewed PR #1 and hosted documentation CI are verified historical work, not the two **Sprint 1** peer reviews requested for Milestone 2. The Sprint 1 PRs, real time spent and team retrospective **must be completed by the students**. Do not claim they happened simply because this document exists.

## 1. Sprint goal, outcomes and workboard

**Sprint 1 goal:** Specify a maintainable MVP for `checkAvailability` (read-only), `recordApprovedLeave` (state-changing), category-specific policy decisions, notification/storage/time interfaces, and test-first verification. The permitted deliverable is a **design and test specification**, not compiled Java software.

**Workboard columns:** `Backlog -> Ready -> Building -> Review -> Done`, combined WIP limit **2** active items across Building and Review, inherited from the team's Milestone 1 working policy. Mark a task Done only when its content is complete, a different teammate reviewed the diff, it was merged, and the repo check gate passed.

| ID | Sprint 1 item | Planned proof | Current package preparation status | Actual GitHub/DoD status |
|---|---|---|---|---|
| S1-01 | Diagnosis and SRP/OCP/LSP | Four change pressures, four smells, before/after UML, contracts | Draft prepared in `01-smells-and-solid-model.md` | **Not Done until reviewed/merged** |
| S1-02 | ISP/DIP and composition root | Narrow interfaces, wiring, notification-failure contract | Draft prepared in `02-interfaces-and-dip.md` | **Not Done until reviewed/merged** |
| S1-03 | Test-first specifications | Two simulated episodes, 18 AAA cases and test doubles | Draft prepared in `03-tdd-and-test-doubles.md` | **Not Done until reviewed/merged** |
| S1-04 | Review, evidence, retro and forecast | 2 real reviewed PRs, hours, retro notes, Sprint 2 plan | This evidence template prepared | **Not Done until genuine evidence entered** |

**Design-first status:** The four draft files are an engineering deliverable in progress; the label "Done" is reserved for actual integration and review evidence. If the team demonstrates without programming, say **"simulated design and test-first specification"**, not "working MVP application".

## 2. Forecast from Milestone 1 and actual-hours comparison

Milestone 1 proposed **8 available person-hours for Ruya + 8 for Israa = 16 hours**, 3 hours coordination/admin reserve (18.75%), 13 net planning hours, 10 selected work hours, and 3 unallocated uncertainty-buffer hours. Those were marked **provisional**, not measured attendance or confirmed actual Sprint 1 hours. No real time logs were provided for Sprint 1; claiming numeric actuals would be fabricated.

| Capacity/accounting item | Milestone 1 provisional forecast | Self-reported estimated actual hours | Variance and explanation |
|---|---|---|---|
| Ruya available | 8 h | Approximately 2 h on Dec 12, 2026; total pending | Final variance pending |
| Israa available | 8 h | Approximately 2 h so far; final total pending | Final variance pending |
| Total gross available | 16 h | **Team to enter** | — |
| Coordination and administration | 3 h reserved | **Team to enter** | — |
| Net planning budget | 13 h | **Team to calculate** | — |
| Tasks planned | 10 h | **Team to enter actual task hours** | — |
| Unallocated uncertainty buffer | 3 h reserved | **Team to report used/unused** | — |

**Fast way to complete honestly:** Each member reports the actual time they spent on Milestone 2 design, review and preparation. Enter those times, compute the combined total and say which task took more/less time than forecast. If precise historical hours were not tracked, identify entries as **retrospective estimates by the student**, not instrumented measurements. Do not silently fill the table with the 8 h proposal as actual time.

## 3. Two genuine peer PR reviews — Appendix C.8 evidence record

**Requirement:** At least **two substantive PR reviews during Sprint 1**, each checking a SOLID contract or AAA completeness and identifying a concrete improvement. The previously merged [Milestone 1 PR #1](https://github.com/royaavision/staffFlow/pull/1) does **not** replace two new Milestone 2 reviews.

| Evidence | Sprint 1 PR A — SOLID/interfaces | Sprint 1 PR B — TDD/retro |
|---|---|---|
| PR URL/number | [PR #2](https://github.com/royaavision/staffFlow/pull/2)| **Fill after real PR exists** |
| Author / reviewer | Ruya authors; Israa reviews (suggested) | Israa authors/revises; Ruya reviews (suggested) |
| Files under review | `01-smells-and-solid-model.md`, `02-interfaces-and-dip.md` | `03-tdd-and-test-doubles.md`, `04-sprint-1-retrospective.md` |
| Reviewer focus | LSP pre/post conditions, SRP/OCP diagram, narrow interfaces and failure ordering | At least 10 AAA cases, off-by-one, unchanged state, clocks, spy/fault-double expectations |
| Concrete improvement identified | Israa identified missing actual working hours in `04-sprint-1-retrospective.md`, line 27, and requested that both students' hours be recorded. | **Enter exact real reviewer observation and file/section** |
| Author correction / commit link | Ruya updated both students' estimated working hours in commit "Update Milestone 2 working hours" on PR #2, replied to Israa's feedback, and resolved the conversation. | **Enter actual edit or explain why suggestion declined** |
| Review outcome and URL | [PR #2 review](https://github.com/royaavision/staffFlow/pull/2) — Israa submitted Request changes; follow-up approval pending. | **Enter actual GitHub review link** |
| CI check/run URL | 2 successful GitHub checks on PR #2; exact run link pending | **Enter actual hosted run result** |
| Merge status | **Pending** | **Pending** |

**Review integrity:** Two PRs can be opened with two file groups, but the creator cannot approve their own PR. Do not invent review comments, approvals, check marks or merge times. GitHub provides the historical proof. The [Milestone 1 PR #1](https://github.com/royaavision/staffFlow/pull/1) is relevant background only.

### Ready-to-use review checklist (not a performed review)

- PR A: Are category policy rules evaluated without writing to the store? Does `SeniorLeavePolicy` return a verdict instead of throwing on a valid over-limit request? Are `Clock`, `LeaveStore`, and `NotificationSender` narrow? Does the record survive a notification failure?
- PR B: Do at least 10 tests have Arrange/Act/Assert and inspect state after rejection? Are adjacent boundaries, exact limits, max+1, past date via FixedClock, one send on success and zero on rejection covered? Does the fault double fail after the record was saved?
- For each: reviewer should name a precise file/section and **a concrete proposed improvement**, not merely write "Looks good". Author applies/addresses feedback. Save actual links above.

## 4. Sprint 1 review — what can be demonstrated

1. **Scope:** the HR officer inspects approved leave without changing data and may submit one approved record if valid, not in the past, within demo category cap, and nonoverlapping for the same employee.
2. **SOLID:** before/after UML identifies separate policy, store, clock, notification and coordinator responsibilities; LSP subtype denies by typed verdict, not ad hoc exception.
3. **State invariant:** `[2027-01-10, 2027-01-12)` is adjacent to `[2027-01-12, 2027-01-14)`, so it does not conflict. Rejected requests never save a record or notify.
4. **Failure:** a successful store followed by failed notification returns `CONFIRMED_NOTIFICATION_FAILED` while preserving the record.
5. **TDD:** T01–T18 are specified AAA scenarios; the episodes are simulated, with **no claim that tests ran**.
6. **Engineering process:** show two actual peer-reviewed Sprint 1 PR links and the GitHub Actions status after they exist; until then clearly label process evidence incomplete.

## 5. Sprint 1 retrospective — Appendix C.12 (complete with real team facts)

| Prompt | Current evidence-backed observation | Team-confirmation status |
|---|---|---|
| What went well? | Milestone 1 established a clear leave-period rule and a working CI process. In Milestone 2, we created PR #2, Israa reviewed it, we corrected the missing working hours, and 2 GitHub checks passed. | Ruya's observation; Israa's confirmation pending |
| What was difficult? | Learning how to use GitHub Pull Requests and peer reviews was challenging. We also needed several corrections to the Markdown tables and had to estimate our actual working hours. | Ruya's observation; Israa's confirmation pending |
| Which risk remains? | Our second Pull Request is not completed yet, PR #2 still needs follow-up review, and our final working hours are not confirmed. The TDD examples are specifications, not executed tests. | Ruya's observation; Israa's confirmation pending |
| What one improvement will we carry to Sprint 2? | We propose including one clear boundary-test example and expected result in every future Pull Request, followed by a genuine peer review before merging. | Proposed improvement; Israa's confirmation pending |
| How will we know it improved? | We will check whether future Pull Requests include a clear test scenario, its expected result, and a meaningful review comment from the other teammate. | Proposed measurement; team confirmation pending |
| Who owns the action? | Israa will prepare the second improvement Pull Request, and Ruya will review it. Both students will confirm the final retrospective and working hours. | Proposed ownership; final team confirmation pending |

### Sprint 1 feedback / lecturer feedback

**Milestone 1 lecturer feedback received?** Not provided in the accessible record. Do not claim feedback was resolved without recording the actual feedback and relevant commit. If available, append the concrete comment and how it changed the design; otherwise write **"not provided at drafting time"**.

## 6. Sprint 2 forecast — provisional, capacity-aware

Use the same planning **scenario** as Milestone 1 unless the team reports updated availability. **Provisional gross capacity:** 8 h Ruya + 8 h Israa = 16 h. Coordination/admin reserve: 3 h (18.75%), net budget 13 h. Planned Sprint 2 tasks 10 h, uncertainty buffer 3 h. These are planning numbers, not measured team availability.

| Task / thin-slice forecast | Suggested lead | Proposed effort | Exit criterion |
|---|---|---:|---|
| Decide and document genuine category rules with lecturer/team | Both | 2 h | Policy assumptions confirmed or revised |
| Optional small Java/Python coordinator prototype (language only after lecturer guidance) | Israa | 3 h | Can demonstrate one availability and one recording example |
| Translate priority AAA cases into runnable checks if coding permitted | Ruya | 2 h | Boundary, invalid and state effects observable |
| Peer review, PR feedback and doc/CI update | Both | 2 h | Actual PR link and meaningful review |
| Walkthrough rehearsal and retrospect update | Both | 1 h | Both can explain SRP, OCP, LSP, ISP, DIP and a fake/stub/spy |
| **Planned selected work** | | **10 h** | |
| **Unallocated uncertainty buffer** | | **3 h** | Leave unused unless needed |

**What is deferred:** full payroll, attendance, leave balance/approval lifecycle, MySQL concurrency, authentication, email delivery and a production GUI. Adding any of these without a scope decision would undermine the bounded MVP.

## 7. Submission and evidence checklist

- [x] Draft 2.1–2.4 design/specification documents prepared in this package.
- [ ] Both students confirm temporary category rules and real or transparently estimated Sprint 1 hours.
- [ ] Two **real** Sprint 1 peer PR reviews with concrete improvement and review URLs.
- [ ] Corrections from peer reviews applied, PRs merged and hosted GitHub Actions green on the submitted revision.
- [ ] Team retrospective updated with genuine observations and the chosen Sprint 2 process change.
- [ ] Final `main` ZIP and repository URL submitted via UKH Moodle.

The unchecked boxes are **mandatory human/process completion steps**, not silently satisfied by this draft.
