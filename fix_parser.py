import codecs

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Replace the broken tokenRegexes
broken = """    const tokenRegexes = [
      { type: 'comment', regex: /^\/\/.*/ },
      { type: 'comment_multi', regex: /^\/\*[\s\S]*?\*\// },
      { type: 'string', regex: /^"(?:[^"\\]|\\.)*"/ },
      { type: 'string', regex: /^'(?:[^'\\]|\\.)*'/ },
      { type: 'keyword', regex: /^(?:if|else|for|while|int)\b/ },
      { type: 'identifier', regex: /^[a-zA-Z_]\w*\b/ },
      { type: 'number', regex: /^\d+\.?\d*/ },
      { type: 'punc', regex: /^(?:\+\+|--|\+=|-=|==|!=|<=|>=|&&|\|\||[{}()\[\];,=<>!+\-*/])/ },
      { type: 'whitespace', regex: /^\s+/ }
    ];"""

# We just find the array and replace it directly
start_idx = content.find("const tokenRegexes = [")
end_idx = content.find("];", start_idx) + 2

content = content[:start_idx] + broken + content[end_idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Fixed tokenRegexes in TextParser.ts")
