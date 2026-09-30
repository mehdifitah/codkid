import os
import codecs
import re

# All characters that can be encoded in cp1252
cp1252_chars = "".join(chr(i) for i in range(256) if i not in [0x81, 0x8d, 0x8f, 0x90, 0x9d])
# We have to use the characters that cp1252 maps to.
# Let's just create a string of all valid cp1252 Unicode characters.
valid_cp1252_unicode = "".join(bytes([i]).decode('cp1252') for i in range(256) if i not in [0x81, 0x8d, 0x8f, 0x90, 0x9d])

def fix_file(filepath):
    with codecs.open(filepath, 'rb') as f:
        raw_bytes = f.read()
    
    if raw_bytes.startswith(codecs.BOM_UTF8):
        raw_bytes = raw_bytes[len(codecs.BOM_UTF8):]
        
    try:
        content = raw_bytes.decode('utf-8')
    except Exception as e:
        return

    # We know mojibake of 4-byte UTF-8 emojis (like f0 9f ...) starts with '\u00f0' (ð)
    # 3-byte UTF-8 (like e2 ...) starts with '\u00e2' (â)
    
    def replacer(match):
        s = match.group(0)
        try:
            return s.encode('cp1252').decode('utf-8')
        except:
            return s
            
    # Pattern to match sequences starting with ð or â, followed by 1 to 5 cp1252 characters
    pattern = re.compile(r'[\u00f0\u00e2][' + re.escape(valid_cp1252_unicode) + r']{1,5}')
    
    fixed_content = pattern.sub(replacer, content)
    
    if fixed_content != content:
        print(f"Fixed mojibake in {filepath}")
        with open(filepath, 'wb') as f:
            f.write(fixed_content.encode('utf-8'))

for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith('.vue') or file.endswith('.ts'):
            fix_file(os.path.join(root, file))
