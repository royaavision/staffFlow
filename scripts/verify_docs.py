#!/usr/bin/env python3
"""Static, stdlib-only validation of SE506 StaffFlow Milestone 1 documentation.

This script checks document *presence and structure*, not academic correctness,
execution of software features, or actual GitHub PR/CI evidence.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
M = ROOT / "docs" / "milestone-1"
required = {
    "README.md": (ROOT / "README.md", ["Milestone 1", "deliverables", "Submission"]),
    "01-vision-and-scope.md": (M / "01-vision-and-scope.md", ["Vision statement", "Scope boundary", "DN-01", "DN-02", "revisit"]),
    "02-initial-domain-model.md": (M / "02-initial-domain-model.md", ["invariants", "encapsulation", "classDiagram", "valid request", "conflicting request"]),
    "03-backlog-and-acceptance.md": (M / "03-backlog-and-acceptance.md", ["Ordered Product Backlog", "INVEST", "Actor and value", "AQ-01", "AQ-05"]),
    "04-wireframes-and-plan.md": (M / "04-wireframes-and-plan.md", ["Wireframe A", "Wireframe B", "Wireframe C", "Capacity", "Unallocated uncertainty buffer"]),
    "05-team-agreements-and-dod.md": (M / "05-team-agreements-and-dod.md", ["Definition of Done", "Kanban", "WIP", "pull-request", "CI"]),
    "review record": (ROOT / "docs" / "review" / "peer-review-evidence.md", ["PR number", "Peer reviewer", "Hosted GitHub Actions"]),
    "PR template": (ROOT / ".github" / "pull_request_template.md", ["Problem", "Change", "Checks run", "Review focus", "Limits"]),
    "CI workflow": (ROOT / ".github" / "workflows" / "ci.yml", ["pull_request:", "push:", "bash scripts/check.sh"]),
    "learning guide": (ROOT / "RUYA-READ-ME-FIRST.md", ["four core classes", "acceptance examples"]),
}

problems = []
contents = {}
for name, (path, fragments) in required.items():
    if not path.is_file():
        problems.append(f"Missing: {path.relative_to(ROOT)}")
        continue
    text = path.read_text(encoding="utf-8")
    contents[name] = text
    if not text.strip() or (path.suffix == '.md' and not text.lstrip().startswith('#')):
        problems.append(f"Empty or invalid document heading: {path.relative_to(ROOT)}")
    for fragment in fragments:
        if fragment.casefold() not in text.casefold():
            problems.append(f"Missing required concept {fragment!r}: {path.relative_to(ROOT)}")

model = contents.get("02-initial-domain-model.md", "")
for cls in ("Employee", "LeavePeriod", "LeaveRequest", "LeaveCoordinator"):
    if not re.search(rf"\bclass\s+{cls}\b", model):
        problems.append(f"UML does not define {cls}")
if "```mermaid" not in model:
    problems.append("Missing Mermaid UML block")

backlog = contents.get("03-backlog-and-acceptance.md", "")
for story in ("US-01", "US-02", "US-03", "US-04", "US-05", "EN-01"):
    if story not in backlog:
        problems.append(f"Backlog missing {story}")
for case in range(1, 6):
    anchor = f"### AQ-{case:02d}"
    if anchor not in backlog:
        problems.append(f"Acceptance detail section missing {anchor}")
for marker in ("**Given**", "**When**", "**Then**", "**State afterwards**"):
    if backlog.count(marker) < 5:
        problems.append(f"Expected 5 Given/When/Then/state fields, found <5 for {marker}")

plan = contents.get("04-wireframes-and-plan.md", "")
for view in "ABC":
    if f"Wireframe {view}" not in plan:
        problems.append(f"Missing low-fidelity wireframe {view}")
for marker in ("15–20%", "Net planning budget", "Unallocated uncertainty buffer"):
    if marker not in plan:
        problems.append(f"Capacity section missing {marker}")

for n in range(1, 6):
    filename = M / f"0{n}-"  # also checked explicitly in required map above

if problems:
    print("FAIL: Milestone 1 document structure check")
    for issue in problems:
        print(" -", issue)
    sys.exit(1)

print("PASS: required Milestone 1 files and documentation sections found")
print("PASS: initial UML names all four core classes")
print("PASS: six backlog items (US-01..US-05, EN-01) are referenced")
print("PASS: five Given/When/Then/state acceptance specifications found")
print("PASS: three wireframes and capacity plan present")
print("NOTE: this does NOT establish actual software behaviour, human review, or hosted CI completion")
