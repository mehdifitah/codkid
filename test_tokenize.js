
class TextParser {
  private static tokenize(code: string) {
    const tokens: any[] = [];
    let line = 1;

    const tokenRegexes = [
      { type: 'comment', regex: /^\/\/.*/ },
      { type: 'comment_multi', regex: /^\/\*[\s\S]*?\*\// },
      { type: 'string', regex: /^"(?:[^"\\]|\\.)*"/ },
      { type: 'string', regex: /^'(?:[^'\\]|\\.)*'/ },
      { type: 'keyword', regex: /^(?:if|else|for|while|int)\b/ },
      { type: 'identifier', regex: /^[a-zA-Z_]\w*\b/ },
      { type: 'number', regex: /^\d+\.?\d*/ },
      { type: 'punc', regex: /^(?:\+\+|--|\+=|-=|==|!=|<=|>=|&&|\|\||[{}()\[\];,=<>!+\-*/])/ },
      { type: 'whitespace', regex: /^\s+/ }
    ];

    let remaining = code;
    
    while (remaining.length > 0) {
      let matched = false;
      for (const { type, regex } of tokenRegexes) {
        const m = remaining.match(regex);
        if (m) {
          const val = m[0];
          if (type !== 'whitespace' && type !== 'comment' && type !== 'comment_multi') {
             tokens.push({ type, value: val, line });
          }
          line += (val.match(/\n/g) || []).length;
          remaining = remaining.substring(val.length);
          matched = true;
          break;
        }
      }
      if (!matched) {
        remaining = remaining.substring(1);
      }
    }
    
    return tokens;
}
const tokens = TextParser.tokenize("say('Luna', 'Welcome to my story!');");
console.log(tokens);
