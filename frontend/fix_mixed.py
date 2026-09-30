import os
import codecs
import re

def fix_mixed_mojibake(filepath):
    with codecs.open(filepath, 'rb') as f:
        raw_bytes = f.read()
    
    if raw_bytes.startswith(codecs.BOM_UTF8):
        raw_bytes = raw_bytes[len(codecs.BOM_UTF8):]
        
    try:
        content = raw_bytes.decode('utf-8')
    except Exception as e:
        return

    # Find sequences of characters that look like cp1252 mojibake.
    # We will encode them to cp1252 and decode to utf-8.
    def replacer(match):
        s = match.group(0)
        try:
            return s.encode('cp1252').decode('utf-8')
        except:
            return s

    # Regex to match 2 or more characters that are typical of UTF-8 decoded as cp1252
    # e.g., \u00c0-\u00ff
    fixed_content = re.sub(r'[\u0080-\u00ff]{2,}', replacer, content)
    
    if fixed_content != content:
        print(f"Fixed mixed mojibake in {filepath}")
        with open(filepath, 'wb') as f:
            f.write(fixed_content.encode('utf-8'))

for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith('.vue') or file.endswith('.ts'):
            fix_mixed_mojibake(os.path.join(root, file))

