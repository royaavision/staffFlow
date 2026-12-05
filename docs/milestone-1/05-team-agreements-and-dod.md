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
