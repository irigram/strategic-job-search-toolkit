# Maintainer tool only. Toolkit users do not need this file.
# Checks that the core-rules block is word for word the same in
# project-instructions.md and skills/lets-apply/SKILL.md, and checks the
# skill frontmatter.
# Usage, from the repository root:
#   python3 tools/check_core_rules.py project-instructions.md skills/lets-apply/SKILL.md
import sys, difflib, re
START, END = "[CORE RULES START]", "[CORE RULES END]"
def block(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    s = [i for i, l in enumerate(lines) if l.strip() == START]
    e = [i for i, l in enumerate(lines) if l.strip() == END]
    if len(s) != 1 or len(e) != 1 or e[0] <= s[0]:
        sys.exit(f"FAIL {path}: need exactly one start marker before one end marker (found {len(s)} start, {len(e)} end)")
    return lines[s[0]:e[0] + 1]
a, b = sys.argv[1], sys.argv[2]
ba, bb = block(a), block(b)
if ba != bb:
    print("".join(difflib.unified_diff([l+"\n" for l in ba], [l+"\n" for l in bb], a, b)))
    sys.exit("FAIL: core-rules blocks differ")
print(f"PASS: core-rules blocks identical ({len(ba)} lines, {sum(len(l.split()) for l in ba)} words)")
text = open(b, encoding="utf-8").read()
fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
if not fm: sys.exit("FAIL: SKILL.md has no frontmatter")
f = dict(l.split(": ", 1) for l in fm.group(1).splitlines())
n, d = f.get("name", ""), f.get("description", "")
print(f"name={n!r} ok={bool(re.fullmatch(r'[a-z0-9-]{1,64}', n)) and 'claude' not in n and 'anthropic' not in n}")
print(f"description length={len(d)} (<=200: {len(d) <= 200})")
body = len(text[fm.end():].splitlines())
print(f"SKILL.md body lines={body} (<500: {body < 500})")
if not (re.fullmatch(r'[a-z0-9-]{1,64}', n) and 'claude' not in n and 'anthropic' not in n and len(d) <= 200 and body < 500):
    sys.exit("FAIL: SKILL.md name, description or length")
