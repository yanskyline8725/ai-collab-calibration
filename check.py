"""Check package structure and synthetic case coverage. Python 3.10+."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
entry = root / "skills/ai-collab-calibration/SKILL.md"
body = entry.read_text(encoding="utf-8")
if not re.match(r"^---\nname: ai-collab-calibration\ndescription: .+\n---", body):
    raise ValueError("Invalid skill metadata")
for doc in [entry, *entry.parent.glob("references/*.md"), root / "README.md", root / "SOURCES.md"]:
    links = re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8"))
    for link in links:
        if link.startswith("https://"):
            continue
        path = (doc.parent / link).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f"Invalid link in {doc.name}: {link}")
for name in ("diagnosis", "rules", "store-template", "task-execution"):
    ref = f"references/{name}.md"
    if ref not in body or not (entry.parent / ref).is_file():
        raise ValueError(ref)
cases = (root / "evals/cases.md").read_text(encoding="utf-8")
ids = re.findall(r"^\| ([A-Z]+\d+) \|", cases, re.M)
counts = dict(Q=6, L=7, D=3, B=1, P=1, T=6)
expected = {f"{k}{i+1}" for k, count in counts.items() for i in range(count)}
if set(ids) != expected or len(ids) != len(expected):
    raise ValueError(ids)
print("OK: metadata, references, 24 unique case IDs")
