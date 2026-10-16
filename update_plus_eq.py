import codecs
import re

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

new_plus_eq = """          else if (next && next.value === '+=') {
            current += 2;
            const valT = tokens[current++];
            this.consumeSemi(current, tokens, result, t.line);
            return { type: 'ADD_TO_VARIABLE', variable: t.value, value: Number(valT?.value || 0), sourceLine: t.line }; 
          }"""

content = re.sub(
    r"          else if \(next && next\.value === '\+='\).*?          \}",
    new_plus_eq,
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("TextParser.ts fixed += to return ADD_TO_VARIABLE")
