import os

# One-line entry: the too-honest excuse for missing a deadline.
# Revised after a local run: kept the bug-to-feature arc, under 140 chars.
LINE = "Sorry, the deadline slipped because I spent Monday fixing a bug I introduced Friday, then Tuesday documenting it like it was a feature."
assert 1 <= len(LINE) <= 140

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
