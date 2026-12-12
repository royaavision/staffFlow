# StaffFlow Milestone 1 — peer pull-request review evidence record

**Status: REAL GITHUB REVIEW COMPLETED (PR #1, approved by peer reviewer).** Items that did not happen are marked as missing below.

## PR record — filled from the actual GitHub pull request

| Evidence field | Verified value |
|---|---|
| Repository URL | https://github.com/royaavision/staffFlow |
| PR number and URL | #1 — https://github.com/royaavision/staffFlow/pull/1 |
| PR title | Clarify employee leave availability rules |
| PR author | Ruya Hashim Muhammad (`royaavision`) |
| Peer reviewer (different student) | Israa Fateh Qasim (`israafateh98-png`) |
| Reviewed commit SHA | `2a717fd` (branch `docs/clarify-availability-rule`) |
| Reviewer comment and file/section | `docs/milestone-1/03-backlog-and-acceptance.md`, new section "Clarification: Leave Availability Results". Review: https://github.com/royaavision/staffFlow/pull/1#pullrequestreview-6314988850 |
| Blocking issue or confirmed check | No blocking issue. Confirmed: AVAILABLE, UNAVAILABLE and INVALID_PERIOD are clearly defined; the enquiry is stated as read-only (never creates, deletes or changes leave records); the Jan 10–12 example correctly treats the end date as excluded, so it does not overlap a period starting Jan 12. Suggested improvements: (1) UNAVAILABLE should say "approved leave for the same employee"; (2) write the example as `[2027-01-10, 2027-01-12)` to match the rest of the file. Also noted: no GitHub Actions workflow runs, so the PR had no CI check. |
| Correction commit (if any) | **Missing** — suggestions not yet applied |
| Reviewer decision | **Approved** |
| Local `bash scripts/check.sh` result | **Missing** — not yet run and recorded |
| Hosted GitHub Actions run URL / conclusion | **Missing** — no workflow has run. The workflow folder is named `.gethub` instead of `.github`, so GitHub does not detect it. |
| Merge timestamp (if applicable) | **Not merged yet** |

## Review focus checklist

- [ ] Check `01-vision-and-scope.md` matches the same employee/date rule as other documents.
- [ ] Check `02-initial-domain-model.md` has coherent class roles and public/private notation.
- [x] Check the conflict and adjacent-day cases against the `[start, end)` convention. (Adjacent-day case checked in PR #1.)
- [ ] Check all five acceptance examples assert **unchanged leave records** after enquiry.
- [ ] Check wireframes A/B/C include dates, outcomes and read-only enquiry.
- [ ] Check both students' **real** capacity availability and a 15–20% reserve.
- [ ] Check script on a fresh repository checkout and attach successful run evidence.

Unticked items were outside the scope of PR #1 and have not been reviewed yet.
