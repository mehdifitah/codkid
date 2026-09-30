import re

with open("src/i18n.ts", "r", encoding="utf-8") as f:
    lines = f.readlines()

keys = []
duplicates = []
for i, line in enumerate(lines):
    match = re.match(r"\s*([a-zA-Z0-9_']+)\s*:", line)
    if match:
        key = match.group(1)
        if key in keys:
            duplicates.append((i+1, key))
        else:
            keys.append(key)

print(duplicates)
