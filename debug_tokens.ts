import { TextParser } from "./frontend/src/coding-engine/TextParser.ts";

console.log((TextParser as any).tokenize(`showScore(score);`));
