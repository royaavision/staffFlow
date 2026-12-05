# StaffFlow Milestone 1 — peer pull-request review evidence record

**Status: AWAITING REAL GITHUB REVIEW.** This file is a record template and must not be represented as a completed review. A real peer reviewer, GitHub URL and actions are required by Deliverable 1.5.

## PR record — to fill from an actual GitHub pull request

| Evidence field | Verified value |
|---|---|
| Repository URL | **Not yet provided** |
| PR number and URL | **Not yet created** |
| PR title | **Not yet created** (suggestion: `docs: review StaffFlow UML and acceptance examples`) |
| PR author | **Not yet provided** |
| Peer reviewer (different student) | **Not yet provided** |
| Reviewed commit SHA | **Not yet available** |
| Reviewer comment and file/section | **Not yet recorded** |
| Blocking issue or confirmed check | **Not yet recorded** |
| Correction commit (if any) | **Not yet available** |
| Reviewer decision | **Not yet available** |
| Local `bash scripts/check.sh` result | **Run and record real output** |
| Hosted GitHub Actions run URL / conclusion | **Not yet available** |
| Merge timestamp (if applicable) | **Not yet available** |

## Review focus checklist

- [ ] Check `01-vision-and-scope.md` matches the same employee/date rule as other documents.
- [ ] Check `02-initial-domain-model.md` has coherent class roles and public/private notation.
- [ ] Check the conflict and adjacent-day cases against the `[start, end)` convention.
- [ ] Check all five acceptance examples assert **unchanged leave records** after enquiry.
- [ ] Check wireframes A/B/C include dates, outcomes and read-only enquiry.
- [ ] Check both students' **real** capacity availability and a 15–20% reserve.
- [ ] Check script on a fresh repository checkout and attach successful run evidence.

## Example of the specificity expected (NOT an actual review)

> On `03-backlog-and-acceptance.md`, I inspected AQ-02 and AQ-03 against the diagram's `LeavePeriod.overlaps` contract. AQ-02 shares January 11 with the stored period and should be unavailable; AQ-03 begins at the stored period's exclusive end and should be available. Both enquiries must preserve the original record set.

## How to complete this file honestly

After uploading the package, ask your teammate to change or comment on one real document in a branch, open a pull request, inspect the actual diff, and add a substantive GitHub review. Copy the real links and names into the table **after the actions occur**. If the review or CI did not occur by submission, leave the missing evidence explicitly marked as missing.
