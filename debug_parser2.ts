import { TextParser } from "./frontend/src/coding-engine/TextParser.ts";

console.log(TextParser.parse(`
      int score = 0;
      score = score + 10;
      showScore(score);
`).errors);

console.log(TextParser.parse(`
      int score = 0;
      move("hero", 50, 0);
      if (touching("hero", "coin1")) {
          hide("coin1");
          score = score + 10;
      }
      showScore(score);
`).errors);
