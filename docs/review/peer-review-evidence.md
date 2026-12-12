# Peer review evidence — Milestone 1

Status: done. Israa reviewed and approved Ruya's pull request #1 on GitHub.

| Item | Details |
|---|---|
| Repository | https://github.com/royaavision/staffFlow |
| Pull request | #1 — https://github.com/royaavision/staffFlow/pull/1 |
| PR title | Clarify employee leave availability rules |
| Author | Ruya Hashim Muhammad (royaavision) |
| Reviewer | Israa Fateh Qasim (israafateh98-png) |
| Commit reviewed | 2a717fd, branch docs/clarify-availability-rule |
| File reviewed | docs/milestone-1/03-backlog-and-acceptance.md (new "Clarification: Leave Availability Results" section) |
| Review link | https://github.com/royaavision/staffFlow/pull/1#pullrequestreview-6314988850 |
| Decision | Approved |
| Merged | Not yet |

## What I checked

- The three results (AVAILABLE, UNAVAILABLE, INVALID_PERIOD) are explained clearly.
- Checking availability is read-only. It does not add, delete or change any leave records.
- Dates use an excluded end date. Leave from Jan 10 to Jan 12 does not clash with a new period starting Jan 12.

## Suggestions I made

1. UNAVAILABLE should say "approved leave for the same employee", like the README does.
2. Write the date example as [2027-01-10, 2027-01-12) so it matches the rest of the file.

These are not fixed yet.

## Automatic check (CI)

Not working yet. The workflow folder is named `.gethub` instead of `.github`, so GitHub Actions never runs. We also have not run `bash scripts/check.sh` locally yet.

## Not reviewed in this PR

This PR only changed one section of 03-backlog-and-acceptance.md, so the other documents (vision, UML, wireframes, capacity plan) were not part of this review.
