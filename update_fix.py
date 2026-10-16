import codecs

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace(
    "'wait', 'show', 'hide'].includes(funcName)",
    "'wait', 'show', 'hide', 'showScore'].includes(funcName)"
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Update ExecutionEngine.ts reset() for objects
old_reset = """      resumeTime: 0
    };
    this.stack = [];"""

new_reset = """      resumeTime: 0,
      objects: this.world.objects ? JSON.parse(JSON.stringify(this.world.objects)) : [],
      score: 0
    };
    this.stack = [];"""

content = content.replace(old_reset, new_reset)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Fixed Parser showScore include and Engine objects reset")
