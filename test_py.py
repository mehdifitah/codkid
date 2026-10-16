import re

with open('frontend/src/coding-engine/TextParser.ts', 'r') as f:
    code = f.read()

code = re.sub(r'import .*;', '', code)
code = re.sub(r'export ', '', code)
code = re.sub(r'export interface .*?\{.*?\}', '', code, flags=re.DOTALL)
code = re.sub(r': ParseResult', '', code)
code = re.sub(r': Command \| null', '', code)
code = re.sub(r': Command\[\]', '', code)
code = re.sub(r': Command', '', code)
code = re.sub(r': any\[\]', '', code)
code = re.sub(r': string\[\]', '', code)
code = re.sub(r': number', '', code)
code = re.sub(r': string', '', code)
code = re.sub(r': any', '', code)
code = re.sub(r'<any>', '', code)
code = re.sub(r'as any', '', code)

final_script = code + """
const codeToParse = "scene('forest');\\nshow('Luna');\\nsay('Luna', 'Welcome to my story!');\\nwait(2);\\nscene('castle');\\nsay('Luna', 'Now we are at the castle!');";
console.log("--- TOKENS ---");
console.log(JSON.stringify(TextParser.tokenize(codeToParse), null, 2));
console.log("--- PARSE RESULT ---");
console.log(JSON.stringify(TextParser.parse(codeToParse), null, 2));
"""

with open('test.js', 'w') as f:
    f.write(final_script)
