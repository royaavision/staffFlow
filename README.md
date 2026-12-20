# StaffFlow — SE506 Milestones 1 and 2

**Full title:** StaffFlow: An Object-Oriented Human Resources Management System  
**Module:** SE506 Object Oriented Development and Agile Practices, University of Kurdistan Hewlêr  
**Module leader:** Dr. Polla Abdulhamid Fattah  
**Team members:** Ruya Hashim Muhammad and Israa Fateh Qasim (two-student team, as directed in class)  
**Project title status:** Approved by module leader (as reported by team)  
**Deliverable status:** Milestone 1 planning and Milestone 2 SOLID/TDD design specifications. There is no implemented HR application or executed behavioural test suite.

## Current Milestone 2 package

| Deliverable | Document |
|---|---|
| 2.1 Smells, SRP/OCP/LSP and before/after UML | [01-smells-and-solid-model.md](docs/milestone-2/01-smells-and-solid-model.md) |
| 2.2 ISP/DIP, failure contract and composition root | [02-interfaces-and-dip.md](docs/milestone-2/02-interfaces-and-dip.md) |
| 2.3 Two simulated TDD episodes, 20 AAA specifications and doubles | [03-tdd-and-test-doubles.md](docs/milestone-2/03-tdd-and-test-doubles.md) |
| 2.4 Workboard, actual-hours estimates, PR evidence and retrospective | [04-sprint-1-retrospective.md](docs/milestone-2/04-sprint-1-retrospective.md) |

The fixture uses fictional E01/E02 employees and half-open date periods: `[2027-01-10, 2027-01-12)` covers Jan 10 and 11. Availability is read-only. Ruya reports both students confirmed the STANDARD 2-day and SENIOR 4-day recording caps as fictional teaching assumptions, not real HR policy. [PR #2](https://github.com/royaavision/staffFlow/pull/2), [PR #3](https://github.com/royaavision/staffFlow/pull/3), and [PR #4](https://github.com/royaavision/staffFlow/pull/4) contain genuine reviews and merges; Deliverable 2.4 explains the review-rubric limitation. The [hosted documentation run](https://github.com/royaavision/staffFlow/actions/runs/50530177430) passed on merge commit [`bed4950`](https://github.com/royaavision/staffFlow/commit/bed495011fd624931d1f71c693584e828775a5f1). New edits require a new run on their final SHA.

## Milestone 1 archive — five kickoff deliverables

## Fast navigation — the five required deliverables

| Requirement | File |
|---|---|
| 1.1 Vision, scope, assumptions, two decision notes | [01-vision-and-scope.md](docs/milestone-1/01-vision-and-scope.md) |
| 1.2 Initial object model, leaks/invariants, UML, traces | [02-initial-domain-model.md](docs/milestone-1/02-initial-domain-model.md) |
| 1.3 Six-item backlog, story card, INVEST, five acceptance examples | [03-backlog-and-acceptance.md](docs/milestone-1/03-backlog-and-acceptance.md) |
| 1.4 Three wireframes, capacity-aware Sprint 1 plan | [04-wireframes-and-plan.md](docs/milestone-1/04-wireframes-and-plan.md) |
| 1.5 Definition of Done, team agreement, Kanban, PR/CI policy | [05-team-agreements-and-dod.md](docs/milestone-1/05-team-agreements-and-dod.md) |

**Reviewer evidence:** [peer-review-evidence.md](docs/review/peer-review-evidence.md) records the actual Milestone 1 [PR #1](https://github.com/royaavision/staffFlow/pull/1) review.
**Integration explanation:** [how the two students' work was unified](docs/team-design-alignment.md).  
**Visual wireframes:** [three shared designs](docs/figures/).  
**Quick learning and presentation guide:** [RUYA-READ-ME-FIRST.md](RUYA-READ-ME-FIRST.md).

## Controlled StaffFlow scenario

The HR officer manages a **small fictional set** of employees and approved leave records. The next planned thin vertical slice is **US-03: check whether employee E01 is available for one date period**. The enquiry is read-only. The design treats date periods as **start-inclusive, end-exclusive**, so `[2027-01-10, 2027-01-12)` includes Jan 10 and Jan 11 but not Jan 12. A request is unavailable only if it overlaps an approved leave record for the **same employee**.

The model also specifies an HR-officer operation to record an approved leave request, so the UML can trace an accepted and a conflicting request. **These operations are designed, not represented as implemented code.** Full attendance, payroll, authentication, employee self-service, persistence, cancellation and concurrency are deferred.

## Verification instructions

From a terminal in this repository:

```bash
bash scripts/check.sh
```

This runs static structure checks for both milestones. GitHub Actions repeats them on push and pull requests. **These checks do not verify OOP quality, real peer review, or application behaviour.** The 20 AAA cases are specifications, not 20 passing software tests.

## Submission and remaining team decisions

1. Ruya reports both students agreed to the boundary-example PR practice for Sprint 2, Israa confirmed the remaining retrospective observations, and both confirmed an 8-hour-per-student Sprint 2 planning estimate. The available Sprint 1 hour estimates are documented; unrecorded time remains unknown.
2. [Merged PR #4](https://github.com/royaavision/staffFlow/pull/4) contains Israa's genuine AAA-focused review, the T20 correction and her approval. Whether it falls within the lecturer's Sprint 1 timing still needs checking.
3. GitHub Actions [passed on merge commit `bed4950`](https://github.com/royaavision/staffFlow/actions/runs/50530177430). Check it again on the final `main` SHA if later edits are merged.
4. Check the actual Moodle format, group/individual requirement, deadline and whether university IDs are required; submit only as instructed by the lecturer.

## Team details — to complete before submission

| Role | Name | University ID (if required) |
|---|---|---|
| Team member 1 (vision/backlog/planning lead) | Ruya Hashim Muhammad | Not provided (add if required) |
| Team member 2 (UML/wireframes/repository lead) | Israa Fateh Qasim | Not provided (add if required) |

## Source alignment

Prepared against the five user-provided screenshots of the **SE506 Project Milestone 1 Specification** (sections 1–5) and the course textbook **Object Oriented Development and Agile Practices** by Dr. Polla Abdulhamid Fattah (Chapters 2–4, Appendix C templates C.2, C.3, C.4, C.6, C.7 and C.8). The instructor's classroom instruction for two-person teams and acceptance of the StaffFlow title takes precedence over the generic team and domain suggestions in the screenshot specification, as reported by the student.


## Final team package

The consolidated Word report `StaffFlow-Milestone1-Combined.docx` is a historical Milestone 1 package. The milestone Markdown files and linked GitHub history show the current design and evidence.
