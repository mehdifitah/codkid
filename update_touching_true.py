import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("Math.abs(o1.x - o2.x) < 50 && Math.abs(o1.y - o2.y) < 50;", "true;")

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)
