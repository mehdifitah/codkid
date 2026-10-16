import codecs

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("let isTouching = false;", "")
content = content.replace("isTouching = true;", "")

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)
