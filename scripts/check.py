"""Repository checks: relative links and anchors, prompt ids, obvious secrets and private data."""
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=root,
                       capture_output=True, text=True, check=True).stdout.split("\0")
files = [root / f for f in files if f]
problems = []


def anchors(path):
    text = re.sub(r"```.*?```", "", path.read_text(), flags=re.S)
    return {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")
            for h in re.findall(r"^#{1,6} (.+)$", text, flags=re.M)}


BAD = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "token": r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}|sk-[A-Za-z0-9_-]{24,}|AKIA[0-9A-Z]{16}|xox[baprs]-[\w-]{10,})",
    "home path": r"(/home/|/Users/)[a-z][\w.-]+",
    "email": r"[\w.+-]+@(?!users\.noreply\.github\.com|anthropic\.com)[\w-]+\.(com|org|net|io|dev)\b",
    "private address": r"\b(192\.168|10\.\d+|100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\.\d+\.\d+\b|\.ts\.net\b",
}

for path in files:
    rel = path.relative_to(root)
    text = path.read_text(errors="replace")
    for name, pattern in BAD.items():
        if match := re.search(pattern, text):
            problems.append(f"{rel}: possible {name}: {match.group(0)[:12]}...")
    if path.suffix != ".md":
        continue
    for target in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"```.*?```", "", text, flags=re.S)):
        if "://" in target:
            continue
        name, _, anchor = target.partition("#")
        dest = (path.parent / name).resolve() if name else path
        if not dest.exists():
            problems.append(f"{rel}: broken link {target}")
        elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
            problems.append(f"{rel}: missing anchor {target}")

defined = set(re.findall(r"^## (P-[A-Z]+)", (root / "docs/prompts.md").read_text(), flags=re.M))
defined.add("P-AUDIT")
for path in files:
    if path.suffix == ".md" and "research" not in path.parts:
        for missing in set(re.findall(r"\bP-[A-Z]+\b", path.read_text())) - defined:
            problems.append(f"{path.relative_to(root)}: unknown prompt id {missing}")

# Prompts repeated in the simulation must not drift from the originals.
def blocks(path, pattern):
    return dict(re.findall(pattern, (root / path).read_text(), flags=re.M | re.S))


original = blocks("docs/prompts.md", r"^## (P-[A-Z]+)\n.*?```text\n(.*?)```")
for pid, body in re.findall(r"<!-- (P-[A-Z]+) -->\n```text\n(.*?)```", (root / "docs/simulation.md").read_text(), flags=re.S):
    if original.get(pid) != body:
        problems.append(f"docs/simulation.md: {pid} differs from docs/prompts.md")

print("\n".join(problems) or f"OK: {len(files)} files")
sys.exit(bool(problems))
