import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_touching = """           if (this.currentState.objects) {
             const o1 = this.currentState.objects.find(o => o.id === condition.left);
             const o2 = this.currentState.objects.find(o => o.id === condition.right);
             if (o1 && o2 && o1.visible && o2.visible) {
               // 50x50 bounding box overlap
               return true;
             }
           }
           return false;"""

new_touching = """           if (this.currentState.objects) {
             const o1 = this.currentState.objects.find(o => o.id === condition.left);
             const o2 = this.currentState.objects.find(o => o.id === condition.right);
             console.log("EVAL TOUCHING", condition.left, condition.right, "o1:", !!o1, "o2:", !!o2);
             if (o1 && o2 && o1.visible && o2.visible) {
               return Math.abs(o1.x - o2.x) < 50 && Math.abs(o1.y - o2.y) < 50;
             }
           }
           return false;"""

content = content.replace(old_touching, new_touching)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)
