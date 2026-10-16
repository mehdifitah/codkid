import { TextParser } from "./frontend/src/coding-engine/TextParser";
const code = `scene('forest');
show('Luna');
say('Luna', 'Welcome to my story!');
wait(2);
scene('castle');
say('Luna', 'Now we are at the castle!');`;
console.log(JSON.stringify(TextParser.parse(code), null, 2));
