import codecs

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_if = """      // if (...) { ... }
      if (t.type === 'keyword' && t.value === 'if') {
        current++;
        if (tokens[current]?.value === '(') current++;
        
        // Parse condition
        let left = '';
        let op = '';
        let right = '';
        
        if (tokens[current] && tokens[current].value === 'pathClear') {
            left = 'pathClear';
            current++;
            if (tokens[current]?.value === '(') current++;
            if (tokens[current]?.value === ')') current++;
        } else {
            if (tokens[current] && tokens[current].value !== ')') left = tokens[current++].value;
            if (tokens[current] && tokens[current].value !== ')') op = tokens[current++].value;
            if (tokens[current] && tokens[current].value !== ')') right = tokens[current++].value;
        }

        while (current < tokens.length && tokens[current].value !== ')') current++;
        if (tokens[current]?.value === ')') current++;"""

new_if = """      // if (...) { ... }
      if (t.type === 'keyword' && t.value === 'if') {
        current++;
        if (tokens[current]?.value === '(') current++;
        
        // Parse condition
        let left = '';
        let op = '';
        let right = '';
        let isTouching = false;
        
        if (tokens[current] && tokens[current].value === 'pathClear') {
            left = 'pathClear';
            current++;
            if (tokens[current]?.value === '(') current++;
            if (tokens[current]?.value === ')') current++;
        } else if (tokens[current] && tokens[current].value === 'touching') {
            isTouching = true;
            op = 'TOUCHING';
            current++;
            if (tokens[current]?.value === '(') current++;
            if (tokens[current] && tokens[current].type === 'string') {
              left = tokens[current].value.replace(/^["']|["']$/g, '');
              current++;
            }
            if (tokens[current]?.value === ',') current++;
            if (tokens[current] && tokens[current].type === 'string') {
              right = tokens[current].value.replace(/^["']|["']$/g, '');
              current++;
            }
            if (tokens[current]?.value === ')') current++;
        } else {
            if (tokens[current] && tokens[current].value !== ')') left = tokens[current++].value;
            if (tokens[current] && tokens[current].value !== ')') op = tokens[current++].value;
            if (tokens[current] && tokens[current].value !== ')') right = tokens[current++].value;
        }

        while (current < tokens.length && tokens[current].value !== ')') current++;
        if (tokens[current]?.value === ')') current++;"""

content = content.replace(old_if, new_if)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("TextParser.ts updated to support touching() condition")
