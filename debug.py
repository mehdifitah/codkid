import re
with open("frontend/src/coding-engine/ExecutionEngine.ts", "r", encoding="utf-8") as f:
    content = f.read()

idx = content.find("case 'SAY':")
if idx != -1:
    print(repr(content[idx:idx+200]))
else:
    print("NOT FOUND")
