# How Ruya and Israa's work was combined

**StaffFlow: An Object-Oriented Human Resources Management System**  
**Team:** Ruya Hashim Muhammad and Israa Fateh Qasim  
**Module:** SE506 — Milestone 1 (Sprint 0)

## What each student contributed

| Source of proposal | Incorporated content in this shared package |
|---|---|
| Ruya's working documents | Vision, scope, decision notes, prioritized backlog, INVEST story assessment, five acceptance examples, capacity proposal, team agreements and initial controlled model |
| Israa's Word draft (`StaffFlow_Milestone1.docx`) | Employee / LeavePeriod / LeaveRequest / LeaveCoordinator class responsibilities, encapsulation ideas, overlap scenarios, UML modelling approach, and the three screen designs |
| Shared reconciliation | One stable date convention, one first thin slice, the same fictional employee set, and consistent expected state changes |

## Why the drafts looked different

The drafts are about the **same HR management project**, but they explored different levels of feature complexity. Israa's version proposed a request workflow with approvals, rejections, categories, and leave balance deduction. Ruya's milestone plan chose the smallest first Sprint 1 slice: **read-only availability enquiry**. Both belong to StaffFlow, but the broader workflow comes **later**.

## Agreed rules for this submission

1. **Date ranges use `[start, end)`**: include the first date, exclude the last date. `[2027-01-10, 2027-01-12)` covers two days: Jan 10 and Jan 11.
2. **Availability checks are read-only**: no record, ID, or leave balance can change during an enquiry.
3. **Approved leave for the same employee blocks overlapping periods**; another employee's leave does not block it.
4. **Recording a conflicting approved leave period fails without storing a new record.** A future request-tracking workflow can separately store rejected requests.
5. **Approval statuses, senior/standard categories, and leave balances** from Israa's initial design are documented as future extensions and are not claimed as currently implemented.
6. The example dates and employee IDs are fictional. Wireframes and UML are designs, not a functioning application.

## What changed from Israa's draft

| Draft idea | Unified treatment | Reason |
|---|---|---|
| March 10–12 counts as 3 calendar days | January 10–12 covers 2 days `[start, end)` | Boundary rule must match AQ-03 adjacency acceptance example |
| Leave balance deducted on approval | Deferred until an allowance/holiday policy is agreed | Outside the first read-only enquiry |
| `PENDING`, `APPROVED`, `REJECTED` stored lifecycle | Proposed later extension | Current in-memory fixture contains approved leave only |
| `EmployeeCategory` enum | Proposed later extension | Category does not change date overlap checking |
| Sketches of request, result, availability | Updated and included as images in `docs/figures` | Retains screen-design contribution while aligning dates and behavior |
| Java implementation hints | Design examples, not runnable Java | Later implementation language (Java vs Python) needs instructor confirmation |

## Submission and evidence status

This combined package is **prepared for team review and GitHub upload**, not proof that the review or upload occurred. Students must still commit it to an actual repository, perform a real teammate PR review, verify the workflow result, and submit according to the Moodle instructions. Do not leave placeholders presented as actual GitHub evidence.
