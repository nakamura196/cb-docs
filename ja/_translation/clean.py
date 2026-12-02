"""Clean an agy answer into a Markdown file: drop text before the front matter and a wrapping code fence."""
import sys, re
raw, target = sys.argv[1], sys.argv[2]
s = open(raw, encoding="utf-8").read().strip()
m = re.match(r"^```[a-zA-Z]*\n(.*)\n```$", s, re.S)
if m:
    s = m.group(1).strip()
i = s.find("---\n")
if i < 0:
    sys.exit("no front matter")
s = s[i:]
if s.count("---\n") < 2 and not re.search(r"^---$", s[4:], re.M):
    sys.exit("front matter not closed")
open(target, "w", encoding="utf-8").write(s.rstrip() + "\n")
