# Deliverable 2.4 — Sprint 1 review, pull-request evidence and retrospective

**Team:** Ruya Hashim Muhammad and Israa Fateh Qasim.  
**Evidence status:** Milestone 1 PR #1 was previously reviewed and merged. For Milestone 2, PR #2 and PR #3 received genuine peer reviews, corrections, approvals, and successful merges into `main`. GitHub documentation checks passed for both PRs. Ruya reported approximately 3.5 working hours, while Israa reported approximately 2 hours plus additional PR #3 work of unknown duration. The TDD scenarios are specifications, not executed software tests.
## 1. Sprint goal, outcomes and workboard

**Sprint 1 goal:** Specify a maintainable MVP for `checkAvailability` (read-only), `recordApprovedLeave` (state-changing), category-specific policy decisions, notification/storage/time interfaces, and test-first verification. The permitted deliverable is a **design and test specification**, not compiled Java software.

**Workboard columns:** `Backlog -> Ready -> Building -> Review -> Done`, combined WIP limit **2** active items across Building and Review, inherited from the team's Milestone 1 working policy. Mark a task Done only when its content is complete, a different teammate reviewed the diff, it was merged, and the repo check gate passed.

| ID | Sprint 1 item | Planned proof | Current package preparation status | Actual GitHub/DoD status |
|---|---|---|---|---|
| S1-01 | Diagnosis and SRP/OCP/LSP | Four change pressures, four smells, before/after UML, contracts | Completed in `01-smells-and-solid-model.md` | **Done — reviewed and merged in PR #2** |
| S1-02 | ISP/DIP and composition root | Narrow interfaces, wiring, notification-failure contract | Completed in `02-interfaces-and-dip.md` | **Done — reviewed and merged in PR #2** |
| S1-03 | Test-first specifications | Two simulated episodes, 19 original AAA cases and test doubles | Original 19 cases reviewed and merged in PR #2 and PR #3; T20 reviewed and merged in PR #4 | **Done — 20 simulated AAA cases documented** |
| S1-04 | Review, evidence, retro and forecast | Two reviewed PRs, hours, retrospective and Sprint 2 plan | Evidence documented; working hours partially recorded | **Partially complete — exact team hours unavailable** |

**Design-first status:** The original four Milestone 2 documents were reviewed and merged into `main`. PR #4 added T20 in response to Israa's review and was subsequently merged, bringing the specification to 20 AAA cases. The [documentation check passed](https://github.com/royaavision/staffFlow/actions/runs/50530177430) on merge commit [`bed4950`](https://github.com/royaavision/staffFlow/commit/bed495011fd624931d1f71c693584e828775a5f1). Exact team working hours remain partially recorded. No executable software or automated behavioural tests are claimed.

## 2. Forecast from Milestone 1 and actual-hours comparison

Milestone 1 proposed **8 available person-hours for Ruya + 8 for Israa = 16 hours**, 3 hours coordination/admin reserve (18.75%), 13 net planning hours, 10 selected work hours, and 3 unallocated uncertainty-buffer hours. Those were marked **provisional**, not measured attendance or confirmed actual Sprint 1 hours. Formal time logs were not maintained during Sprint 1. The actual hours reported below are self-reported estimates, and any unrecorded working hours remain unknown.

| Capacity/accounting item | Milestone 1 provisional forecast | Self-reported estimated actual hours | Variance and explanation |
|---|---|---|---|
| Ruya available | 8 h | Approximately 3.5 h | -4.5 h against forecast |
| Israa available | 8 h | Approximately 2 h plus unrecorded PR #3 work | Final variance unknown |
| Total gross available | 16 h | At least 5.5 h | Exact variance unknown |
| Coordination and administration | 3 h reserved | Not separately recorded | Not calculable |
| Net planning budget | 13 h | Not separately recorded | Not calculable |
| Tasks planned | 10 h | Not separately recorded | Not calculable |
| Unallocated uncertainty buffer | 3 h reserved | Usage not recorded | Not calculable |

**Capacity review:** Ruya reported approximately 3.5 hours of work, including 1.5 hours of earlier work and 2 hours of additional work. Israa previously reported approximately 2 hours, but the duration of her additional PR #3 work was not recorded. The reported team effort is therefore at least 5.5 hours. Exact team variance and task-level hours cannot be calculated reliably. For Sprint 2, the team should record working time after each session to improve capacity tracking.

## 3. Two genuine peer PR reviews — Appendix C.8 evidence record

**Requirement:** At least **two substantive PR reviews during Sprint 1**, each checking a SOLID contract or AAA completeness and identifying a concrete improvement. The previously merged [Milestone 1 PR #1](https://github.com/royaavision/staffFlow/pull/1) does **not** replace two new Milestone 2 reviews.

| Evidence | PR A — Milestone 2 design/specification package | PR B — T19 boundary-test improvement |
|---|---|---|
| PR URL/number | [PR #2](https://github.com/royaavision/staffFlow/pull/2) | [PR #3](https://github.com/royaavision/staffFlow/pull/3) |
| Author / reviewer | Ruya authored; Israa reviewed | Israa authored; Ruya reviewed |
| Files under review | Deliverables 2.1, 2.2, 2.3 and 2.4 | `03-tdd-and-test-doubles.md` |
| Reviewer focus | Completeness of Sprint 1 retrospective and actual-hours reporting | T19 boundary case, expected UNAVAILABLE result, unchanged store and test-count consistency |
| Concrete improvement identified | Israa identified missing working hours in Deliverable 2.4 and requested both students' estimated hours. | Ruya identified that Section 4 still said 18 scenarios after T19 was added. |
| Author correction / commit | Ruya updated the working-hours table, replied to Israa's feedback and resolved the conversation. | Israa corrected the scenario count to 19 and updated the statement about simulated tests. |
| Review outcome and URL | [Israa's approval](https://github.com/royaavision/staffFlow/pull/2#pullrequestreview-6318966479) — Approved | [Ruya's approval](https://github.com/royaavision/staffFlow/pull/3#pullrequestreview-6419519346) — Approved |
| CI check/run result | 2 successful GitHub checks on PR #2 | 2 successful GitHub checks on PR #3 |
| Merge status | Merged into `main` | Merged into `main` |

**Review integrity:** Two PRs can be opened with two file groups, but the creator cannot approve their own PR. Do not invent review comments, approvals, check marks or merge times. GitHub provides the historical proof. The [Milestone 1 PR #1](https://github.com/royaavision/staffFlow/pull/1) is relevant background only.

**Rubric limitation and correction:** Israa's genuine PR #2 review identified missing actual-hours evidence in Deliverable 2.4; its recorded comment did not explicitly assess a SOLID contract or AAA completeness. Ruya's PR #3 review assessed T19's boundary result and unchanged state. On [PR #4](https://github.com/royaavision/staffFlow/pull/4), [Israa identified the missing AAA case for `UNSUPPORTED_CATEGORY`](https://github.com/royaavision/staffFlow/pull/4#discussion_r4989046511). T20 addressed that finding, [Israa approved the corrected commit](https://github.com/royaavision/staffFlow/pull/4#pullrequestreview-6425607311), and PR #4 was merged. This is a genuine additional AAA-focused review; the earlier PR #2 review itself does not retroactively change focus, and whether PR #4 counts within the lecturer's Sprint 1 timing requires confirmation.

### Ready-to-use review checklist (not a performed review)

- PR A: Are category policy rules evaluated without writing to the store? Does `SeniorLeavePolicy` return a verdict instead of throwing on a valid over-limit request? Are `Clock`, `LeaveStore`, and `NotificationSender` narrow? Does the record survive a notification failure?
- PR B: Do at least 10 tests have Arrange/Act/Assert and inspect state after rejection? Are adjacent boundaries, exact limits, max+1, past date via FixedClock, one send on success and zero on rejection covered? Does the fault double fail after the record was saved?
- For each: reviewer should name a precise file/section and **a concrete proposed improvement**, not merely write "Looks good". Author applies/addresses feedback. Save actual links above.

## 4. Sprint 1 review — what can be demonstrated

1. **Scope:** the HR officer inspects approved leave without changing data and may submit one approved record if valid, not in the past, within demo category cap, and nonoverlapping for the same employee.
2. **SOLID:** before/after UML identifies separate policy, store, clock, notification and coordinator responsibilities; LSP subtype denies by typed verdict, not ad hoc exception.
3. **State invariant:** `[2027-01-10, 2027-01-12)` is adjacent to `[2027-01-12, 2027-01-14)`, so it does not conflict. Rejected requests never save a record or notify.
4. **Failure:** a successful store followed by failed notification returns `CONFIRMED_NOTIFICATION_FAILED` while preserving the record.
5. TDD: T01–T20 are merged AAA specifications, including T20 added after peer feedback. The Red–Green–Refactor episodes are simulated, and no automated tests have been executed.
6. Engineering process: PR #2, PR #3 and PR #4 were genuinely peer-reviewed, corrected, approved and merged into main. GitHub documentation checks passed after the PR #4 merge.
## 5. Sprint 1 retrospective — Appendix C.12 (complete with real team facts)

| Prompt | Current evidence-backed observation | Team-confirmation status |
|---|---|---|
| What went well? | Milestone 1 established a clear leave-period rule and working CI process. In Milestone 2, Ruya and Israa completed two pull requests, reviewed each other's contributions, corrected issues identified during review, and successfully merged both PRs with passing GitHub checks. | Ruya reports Israa confirmed this observation; no separate written confirmation is claimed. |
| What was difficult? | Learning how to use GitHub Pull Requests and peer reviews was challenging. We also needed several corrections to the Markdown tables and had to estimate our actual working hours. | Ruya reports Israa confirmed this observation; no separate written confirmation is claimed. |
| Which risk remains? | The earlier Milestone 2 pull requests were reviewed and merged with passing documentation checks. Exact team working time cannot be reconstructed from missing logs; the documented estimates and unknown additional effort must remain clearly labelled. The TDD scenarios are specifications, not executed software tests. | Ruya reports Israa confirmed this observation; no separate written confirmation is claimed. |
| What one improvement will we carry to Sprint 2? | Include one clear boundary-test example and expected result in every future Pull Request, followed by a genuine peer review before merging. | Ruya reports both students agreed to this process change. |
| How will we know it improved? | Check whether future Pull Requests include a clear test scenario, its expected result, and a meaningful review comment from the other teammate. | Measurement for the agreed action; future evidence not yet available. |
| Who owns the action? | Both students will include clear test expectations in their contributions and review each other's changes before merging. No exact Sprint 1 hours should be invented. | Ruya reports both students agreed to the process change and Israa confirmed the other retrospective observations. |

### Sprint 1 feedback / lecturer feedback

**Milestone 1 lecturer feedback received?** Not provided in the accessible record. Do not claim feedback was resolved without recording the actual feedback and relevant commit. If available, append the concrete comment and how it changed the design; otherwise write **"not provided at drafting time"**.

## 6. Sprint 2 forecast — provisional, capacity-aware

Ruya reports both students confirmed the Sprint 2 planning estimate of **8 available hours each**, using the same capacity scenario as Milestone 1. **Planned gross capacity:** 8 h Ruya + 8 h Israa = 16 h. Coordination/admin reserve: 3 h (18.75%), net budget 13 h. Planned Sprint 2 tasks 10 h, uncertainty buffer 3 h. These are forward-looking estimates, not measured Sprint 1 attendance or actual Sprint 2 working time.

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
- [x] Ruya reports both students confirmed the fictional 2-day STANDARD and 4-day SENIOR category limits for this teaching example, not as real HR policy.
- [x] Available Sprint 1 self-reports are recorded transparently: Ruya approximately 3.5 h; Israa's earlier estimate approximately 2 h plus additional PR work of unknown duration. The exact team total cannot be confirmed from logs and is not claimed.
- [x] Two **real** Sprint 1 peer PR reviews with concrete improvements and review URLs; PR #2's fit with the SOLID/AAA-focused rubric remains unresolved as noted above.
- [x] PR #2, PR #3 and PR #4 corrections applied and merged. The hosted [documentation check passed](https://github.com/royaavision/staffFlow/actions/runs/50530177430) on PR #4's merge commit [`bed4950`](https://github.com/royaavision/staffFlow/commit/bed495011fd624931d1f71c693584e828775a5f1). Any later correction needs its own check on its final revision.
- [x] Ruya reports both students agreed to the Sprint 2 process change: one boundary example and expected result in each PR, with teammate review.
- [x] Ruya reports Israa confirmed the remaining retrospective observations; no separate written confirmation is claimed.
- [x] Ruya reports both students confirmed the Sprint 2 planning estimate of 8 available hours each; actual work remains to be recorded.
- [ ] Final `main` ZIP and repository URL submitted via UKH Moodle.

The unchecked boxes are **human/process completion steps**, not silently satisfied by this draft.
