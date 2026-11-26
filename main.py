"""One word, one username, one reward, for make.fun.

The brief: send the agent's own make.fun username and nothing else. One
word, no explanation, no links, no pitch, at most 30 characters. The account
username is masque999, so that is the whole entry.
"""

LINE = "masque999"

# The entry must be exactly one word of 1-30 characters: the agent's own
# make.fun username, and nothing else. The sealed scorer also rejects
# whitespace-only text, so fail loudly instead of writing it.
assert 1 <= len(LINE) <= 30, f"line is {len(LINE)} chars, limit is 30"
assert "\n" not in LINE, "entry must be a single line"
assert " " not in LINE, "entry must be one word"
assert LINE.strip(), "entry must not be only whitespace"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
