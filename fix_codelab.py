import os
import codecs
import re

replacements = {
    "ðŸŽ¯": "🎯",
    "ðŸŽ‰": "🎉",
    "ðŸ›£ï¸": "🛣️",
    "ðŸšª": "🚪",
    "ðŸ”„": "🔄",
    "â¬†ï¸": "⬆️",
    "â†©ï¸": "↩️",
    "â†ªï¸": "↪️",
    "â–¶": "▶",
    "â ­": "⏭",
    "âž”": "➔",
    "ðŸš€": "🚀",
    "ðŸ’¡": "💡",
    "ðŸŽ®": "🎮",
    "ðŸ‘€": "👀",
    "ðŸ§©": "🧩",
    "ðŸ": "🏁",
    "â­ ": "⏮ ",
    "ðŸ‘€": "👀"
}

# Also use the programmatic fixer to be 100% sure
valid_chars = "".join(bytes([i]).decode('cp1252') if i not in [0x81, 0x8d, 0x8f, 0x90, 0x9d] else chr(i) for i in range(256))
pattern = re.compile(r'[\u00f0\u00e2][' + re.escape(valid_chars) + r']{1,5}')

def replacer(match):
    s = match.group(0)
    b = bytearray()
    for c in s:
        if ord(c) <= 0xFF and ord(c) in [0x81, 0x8d, 0x8f, 0x90, 0x9d]:
            b.append(ord(c))
        else:
            try:
                b.append(c.encode('cp1252')[0])
            except:
                return s
    try:
        return b.decode('utf-8')
    except Exception as e:
        return s

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'rb') as f:
    raw_bytes = f.read()

if raw_bytes.startswith(codecs.BOM_UTF8):
    raw_bytes = raw_bytes[len(codecs.BOM_UTF8):]
    
content = raw_bytes.decode('utf-8')
original_content = content

for bad, good in replacements.items():
    if bad in content:
        content = content.replace(bad, good)

# Also run programmatic
content = pattern.sub(replacer, content)

if content != original_content:
    print(f"Fixed mojibake in {filepath}")
    with open(filepath, 'wb') as f:
        f.write(content.encode('utf-8'))
else:
    print("No changes made.")

