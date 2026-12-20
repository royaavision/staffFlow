#!/usr/bin/env python3
"""Check Milestone 2 document structure, not design quality or software behaviour."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
M2 = ROOT / "docs" / "milestone-2"
REQUIRED = {
    "01-smells-and-solid-model.md": ("change pressures", "structural code smells", "Before UML", "After UML", "SRP", "OCP", "LSP", "Preconditions", "Postconditions", "Invariants"),
    "02-interfaces-and-dip.md": ("NotificationSender", "Clock", "LeaveStore", "fat interface", "Composition root", "constructor-injected", "UNSUPPORTED_CATEGORY", "CONFIRMED_NOTIFICATION_FAILED", "STORAGE_FAILED"),
    "03-tdd-and-test-doubles.md": ("episode 1", "episode 2", "Arrange", "Act", "Assert", "Dummy", "Stub", "Fake", "Spy", "Fault Double", "20 scenarios"),
    "04-sprint-1-retrospective.md": ("Workboard", "actual-hours comparison", "PR #2", "PR #3", "retrospective", "Sprint 2 forecast", "Rubric limitation"),
}

problems = []
texts = {}
for filename, markers in REQUIRED.items():
    path = M2 / filename
    if not path.is_file():
        problems.append(f"Missing {path.relative_to(ROOT)}")
        continue
    value = path.read_text(encoding="utf-8")
    texts[filename] = value
    if not value.lstrip().startswith("# "):
        problems.append(f"Missing top-level heading in {filename}")
    for marker in markers:
        if marker.casefold() not in value.casefold():
            problems.append(f"Missing {marker!r} in {filename}")

solid = texts.get("01-smells-and-solid-model.md", "")
if len(re.findall(r"^\| CP-\d{2} \|", solid, re.MULTILINE)) < 4:
    problems.append("Fewer than four change-pressure table rows")
if len(re.findall(r"^\| \*\*.+\*\* \|", solid, re.MULTILINE)) < 4:
    problems.append("Fewer than four structural-smell table rows")
if solid.count("```mermaid") < 2:
    problems.append("Before/after Mermaid diagrams missing")
if "```mermaid" not in texts.get("02-interfaces-and-dip.md", ""):
    problems.append("Composition-root Mermaid diagram missing")

tests = texts.get("03-tdd-and-test-doubles.md", "")
ids = re.findall(r"^\|\s*\*{1,2}(T\d{2})\*{1,2}\s*\|", tests, re.MULTILINE)
expected = [f"T{i:02d}" for i in range(1, 21)]
if ids != expected:
    problems.append(f"AAA table must contain T01–T20 once in order; found {ids}")
for stage in ("RED", "GREEN", "REFACTOR"):
    if len(re.findall(rf"^\| \*\*{stage}", tests, re.MULTILINE)) < 2:
        problems.append(f"Two simulated {stage} rows required")

retro = texts.get("04-sprint-1-retrospective.md", "")
for number in (2, 3):
    if f"https://github.com/royaavision/staffFlow/pull/{number}" not in retro:
        problems.append(f"Missing PR #{number} evidence link")

if problems:
    print("FAIL: Milestone 2 documentation structure check")
    for issue in problems:
        print(" -", issue)
    sys.exit(1)

print("PASS: four Milestone 2 documents and core sections found")
print("PASS: two diagrams, two simulated TDD episodes and T01–T20 table found")
print("NOTE: this does NOT verify academic quality, real peer review, or software behaviour")
