import codecs

filepath = 'src/coding-engine/ExecutionEngine.ts'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Replace fail signature
content = content.replace(
    "private fail(realMsg: string, friendlyCode: string) {",
    "private fail(realMsg: string, friendlyCode: string, data?: any) {"
)
# Pass data to emitEvent inside fail
content = content.replace(
    "this.emitEvent('ERROR', this.currentState.friendlyError);",
    "this.emitEvent('ERROR', this.currentState.friendlyError, undefined, data);"
)
# Add data to obstacle fail
content = content.replace(
    "this.fail('Hit an obstacle', 'OBSTACLE_COLLISION');",
    "this.fail('Hit an obstacle', 'OBSTACLE_COLLISION', { targetX: x, targetY: y });"
)
# Add data to out of bounds fail
content = content.replace(
    "this.fail('Moved out of bounds', 'OUT_OF_BOUNDS');",
    "this.fail('Moved out of bounds', 'OUT_OF_BOUNDS', { targetX: x, targetY: y });"
)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Updated ExecutionEngine.ts")
