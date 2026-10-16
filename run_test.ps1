const fs = require('fs');
let code = fs.readFileSync('frontend/src/coding-engine/TextParser.ts', 'utf-8');

// remove imports and exports
code = code.replace(/import .*;/g, '');
code = code.replace(/export /g, '');
code = code.replace(/: ParseResult/g, '');
code = code.replace(/: Command \| null/g, '');
code = code.replace(/: Command/g, '');
code = code.replace(/: any\[\]/g, '');
code = code.replace(/: string\[\]/g, '');
code = code.replace(/: number/g, '');
code = code.replace(/: string/g, '');

const finalScript = code + `
const codeToParse = "scene('forest');\\nshow('Luna');\\nsay('Luna', 'Welcome to my story!');\\nwait(2);\\nscene('castle');\\nsay('Luna', 'Now we are at the castle!');";
console.log(JSON.stringify(TextParser.tokenize(codeToParse), null, 2));
console.log(JSON.stringify(TextParser.parse(codeToParse), null, 2));
`;

fs.writeFileSync('test.js', finalScript);
