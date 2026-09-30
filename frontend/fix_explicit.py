import os
import codecs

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
    "âž”": "➔"
}

def fix_file(filepath):
    with codecs.open(filepath, 'rb') as f:
        raw_bytes = f.read()
    
    if raw_bytes.startswith(codecs.BOM_UTF8):
        raw_bytes = raw_bytes[len(codecs.BOM_UTF8):]
        
    try:
        content = raw_bytes.decode('utf-8')
    except Exception as e:
        return

    changed = False
    for bad, good in replacements.items():
        if bad in content:
            content = content.replace(bad, good)
            changed = True
            
    if changed:
        print(f"Fixed explicit mojibake in {filepath}")
        with open(filepath, 'wb') as f:
            f.write(content.encode('utf-8'))

for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith('.vue') or file.endswith('.ts'):
            fix_file(os.path.join(root, file))
