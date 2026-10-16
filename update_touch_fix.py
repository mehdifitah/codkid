import codecs
import re

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_touching = """        case 'TOUCHING':
           if (this.currentState.objects) {
             const o1 = this.currentState.objects.find(o => o.id === condition.left);
             const o2 = this.currentState.objects.find(o => o.id === condition.right);
             if (o1 && o2 && o1.visible !== false && o2.visible !== false) {
               return Math.abs(o1.x - o2.x) < 50 && Math.abs(o1.y - o2.y) < 50;
             }
           }
           return false;"""

content = re.sub(
    r"        case 'TOUCHING':.*?           return false;",
    new_touching,
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)
