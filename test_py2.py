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
const codeToParse = "scene('castle');\\nshow('Merlin');\\nint key = ask('Do you have the secret key?', 'Yes', 'No');\\nif (key == 1) {\\n    say('Merlin', 'You may enter!');\\n} else {\\n    say('Merlin', 'Go away!');\\n}\\n";
console.log(JSON.stringify(TextParser.parse(codeToParse), null, 2));
"""

with open('test.js', 'w') as f:
    f.write(final_script)
