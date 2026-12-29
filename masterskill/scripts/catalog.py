"""Write CATALOG.md: one line per SKILL.md under the given library folder."""
import os
import re
import sys

root = sys.argv[1]
rows = []
for folder, dirs, files in os.walk(root):
    dirs[:] = sorted(d for d in dirs if d not in (".git", "node_modules"))
    if "SKILL.md" not in files:
        continue
    with open(os.path.join(folder, "SKILL.md"), encoding="utf-8", errors="replace") as f:
        text = f.read()
    front = re.match(r"---\s*\n(.*?)\n---", text, re.S)
    front = front.group(1) if front else ""
    # a description runs until the next top-level key
    found = re.search(r"^description:(.*?)(?=^[A-Za-z][\w-]*:|\Z)", front, re.M | re.S)
    desc = " ".join(found.group(1).split()) if found else ""
    desc = re.sub(r"^[>|][+-]?\s*", "", desc).strip("\"'")
    path = os.path.relpath(folder, root).replace(os.sep, "/")
    rows.append((os.path.basename(folder), path, desc[:240]))
    dirs[:] = []  # nested folders belong to this skill

with open(os.path.join(root, "CATALOG.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# Skill catalog\n\n")
    for name, path, desc in sorted(rows):
        f.write(f"- **{name}** (`{path}/SKILL.md`): {desc}\n")
print(len(rows), "skills catalogued;", sum(not r[2] for r in rows), "without a description")
