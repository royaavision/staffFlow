# Ruya — Understand and present StaffFlow Milestone 1 in plain English

## One-minute explanation of our project

"StaffFlow is our planned human-resources system for a small organisation. Our first demonstrable feature is checking whether a specific employee is free of **approved leave** during a chosen date period. We separate this **read-only enquiry** from the action that records a new approved leave request, because checking availability must not change employee leave records. We used four core domain classes in the initial design, planned five acceptance scenarios, drew three simple wireframes, estimated a two-student Sprint 1, and prepared a Git documentation check. Milestone 1 is design/planning work; we are **not claiming that the full Python or MySQL application is already built**."

## Understand the five deliverables in 30 seconds each

1. **Vision and Scope:** Says who uses StaffFlow, the problem, what is included now, what is postponed, and why. Two decision notes explain important design choices and when they should be reconsidered.
2. **UML and Object Design:** Shows the classes as boxes, private information with `-`, public operations with `+`, and relationships as lines. An invariant is a rule that must always be true, such as an end date later than its start.
3. **Backlog and Acceptance:** A backlog is the ordered list of possible work. A user story explains a user, a need and its value. Acceptance examples say **Given** a starting situation, **When** an action happens, **Then** the expected observable result occurs **and** the stored state remains correct.
4. **Wireframes and Capacity:** Wireframes are drawings of screens, **not** finished screens. Capacity is the realistic total team time minus coordination, selected tasks and a spare uncertainty buffer.
5. **DoD / Kanban / Git / CI:** DoD is the common quality checklist for finished work; Kanban shows whether work is Backlog, Ready, Building, Review or Done. Git stores changes, a real PR enables a teammate review, and CI automatically checks required documents on GitHub.

## Four core classes — easy analogy

Imagine a real HR department:

- `Employee` is an employee's identification card.
- `LeavePeriod` is the calendar interval. **It checks its own dates**.
- `LeaveRequest` is the record "E01 has approved leave on Jan 10–11."
- `LeaveCoordinator` is the HR clerk who checks existing records before accepting another one.

The period **cannot** determine whether E01 already has another leave record because it only knows dates. The coordinator can, because it sees the stored records. That is why **responsibility placement matters**.

## The hardest date question — understand it once

Our convention `[2027-01-10, 2027-01-12)` means leave covers **January 10 and 11**, but **not January 12**. Therefore a request starting on Jan 11 overlaps, while a request starting on Jan 12 is merely adjacent and available, assuming no other restrictions.

## The five acceptance examples memorized as meaning (not wording)

| Case | Expected answer | Why? |
|---|---|---|
| No leave records | AVAILABLE | Nothing to clash with |
| Same employee, overlapping dates | UNAVAILABLE | One day is shared |
| Same employee, starts exactly at existing exclusive end | AVAILABLE | Touching edges do not overlap |
| Different employee has leave | AVAILABLE for queried employee | Leave is employee-specific |
| Equal or reversed dates | INVALID_PERIOD | Invalid dates cannot become a leave period |

**All five:** The availability enquiry must leave the record list completely unchanged.

## Likely Dr. Polla questions and model short answers

**Q: Why start with availability?**  
A: It is a small, useful, testable vertical slice with clear inputs and results, and it avoids creating records during a query.

**Q: What is the difference between acceptance criteria and DoD?**  
A: Acceptance criteria define one feature's behaviour. DoD is our common checklist for review, integration, reproducible checks and correct documentation.

**Q: What does encapsulation mean here?**  
A: External code should not directly edit the list of approved leave. The coordinator controls access and checks rules before storing records.

**Q: Why is `LeavePeriod` responsible for validity?**  
A: Only it needs to know its own start and end dates. It can reject invalid construction, keeping valid period objects consistent.

**Q: Why doesn't a passing CI check prove the application works?**  
A: Our present CI checks Markdown structure. We would need executable behavioural tests to prove the real HR enquiry works.

**Q: Has the project been fully programmed?**  
A: No. Milestone 1 permits a planning/model-first package. These are the planned classes and acceptance specifications; implementation comes later.

**Q: Why 3 spare hours in the plan?**  
A: We proposed 16 person-hours, reserved 3 for coordination, planned 10 for selected work and left 3 unallocated for uncertainty. These proposed inputs must be confirmed by the two actual students.

**Q: How does StaffFlow eventually show inheritance and polymorphism?**  
A: Later, meaningful employee subtypes such as FullTimeEmployee and PartTimeEmployee could override a common pay-calculation operation. Those are **future design ideas**, not part of the four-class leave slice and not implemented yet.

## Three items to personalize before submission

1. Fill in both real team names and confirm proposed Sprint 1 availability hours in the README and capacity plan.
2. Ask the teammate to read the UML, verify the assumptions and leave a **real PR review**.
3. Upload the package to GitHub, confirm the **actual** CI result, and submit the repository link and milestone package on Moodle.

## If you have only ten minutes to study

Study: (1) the vision paragraph, (2) four classes, (3) `[start, end)` dates, (4) five acceptance cases, (5) DoD vs acceptance criteria, and (6) why a paper design is not functioning code. You should be able to explain these without memorizing source text.
