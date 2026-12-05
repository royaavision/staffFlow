# StaffFlow — SE506 Milestone 1 (Sprint 0 / Kickoff)

**Full title:** StaffFlow: An Object-Oriented Human Resources Management System  
**Module:** SE506 Object Oriented Development and Agile Practices, University of Kurdistan Hewlêr  
**Module leader:** Dr. Polla Abdulhamid Fattah  
**Team members:** Ruya Hashim Muhammad and Israa Fateh Qasim (two-student team, as directed in class)  
**Project title status:** Approved by module leader (as reported by team)  
**Deliverable status:** Milestone 1 *design-and-planning package*, not a finished application

## Fast navigation — the five required deliverables

| Requirement | File |
|---|---|
| 1.1 Vision, scope, assumptions, two decision notes | [01-vision-and-scope.md](docs/milestone-1/01-vision-and-scope.md) |
| 1.2 Initial object model, leaks/invariants, UML, traces | [02-initial-domain-model.md](docs/milestone-1/02-initial-domain-model.md) |
| 1.3 Six-item backlog, story card, INVEST, five acceptance examples | [03-backlog-and-acceptance.md](docs/milestone-1/03-backlog-and-acceptance.md) |
| 1.4 Three wireframes, capacity-aware Sprint 1 plan | [04-wireframes-and-plan.md](docs/milestone-1/04-wireframes-and-plan.md) |
| 1.5 Definition of Done, team agreement, Kanban, PR/CI policy | [05-team-agreements-and-dod.md](docs/milestone-1/05-team-agreements-and-dod.md) |

**Reviewer evidence:** [peer-review-evidence.md](docs/review/peer-review-evidence.md) — **awaiting actual teammate review**. Never treat the template as a completed review.  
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

This runs static checks on the required Markdown documents, UML, scenarios, wireframes, and key sections. GitHub Actions repeats the same check on push/pull requests. **Static checks verify presence and internal structure, not the correctness of OOP design, the realism of team capacity, or the existence of a genuine review.**

## Submission instructions

1. The team names are entered. Add university IDs if Moodle requires them, and confirm actual planned hours in Deliverable 1.4; never invent them.
2. Agree on the HR policy and initial diagram together; adjust documents consistently if the lecturer clarified any requirement.
3. Create a team GitHub repository, upload/commit this folder's contents, and add your teammate as a collaborator.
4. One student opens a real **pull request** with a small change; the other examines the diff and leaves a **substantive review comment**. Capture the PR URL, reviewer, notes and check result in [peer-review-evidence.md](docs/review/peer-review-evidence.md).
5. Confirm GitHub Actions succeeds on the submitted revision; add its URL if available.
6. Submit the **actual repository link** and the milestone package through Moodle before the deadline. **This ZIP alone is not evidence that steps 3–6 occurred.**

## Team details — to complete before submission

| Role | Name | University ID (if required) |
|---|---|---|
| Team member 1 (vision/backlog/planning lead) | Ruya Hashim Muhammad | Not provided (add if required) |
| Team member 2 (UML/wireframes/repository lead) | Israa Fateh Qasim | Not provided (add if required) |

## Source alignment

Prepared against the five user-provided screenshots of the **SE506 Project Milestone 1 Specification** (sections 1–5) and the course textbook **Object Oriented Development and Agile Practices** by Dr. Polla Abdulhamid Fattah (Chapters 2–4, Appendix C templates C.2, C.3, C.4, C.6, C.7 and C.8). The instructor's classroom instruction for two-person teams and acceptance of the StaffFlow title takes precedence over the generic team and domain suggestions in the screenshot specification, as reported by the student.


## Final team package

The consolidated Word report `StaffFlow-Milestone1-Combined.docx` presents the same five milestone deliverables in one readable document. The Markdown files in this repository remain the editable source of truth. No actual GitHub PR, teammate approval or hosted CI result is claimed by this downloaded copy.
