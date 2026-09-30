import os
import codecs
import re

def replacer(match):
    s = match.group(0)
    # Convert string back to bytes
    try:
        # Some characters were mapped via cp1252, others (the undefined ones) were mapped directly to \u0081 etc.
        # We can try to encode to cp1252, but for \u0081 it will fail.
        # Let's map char by char.
        b = bytearray()
        for c in s:
            if ord(c) <= 0xFF and ord(c) in [0x81, 0x8d, 0x8f, 0x90, 0x9d]:
                b.append(ord(c))
            else:
                b.append(c.encode('cp1252')[0])
        return b.decode('utf-8')
    except Exception as e:
        return s

def fix_file(filepath):
    with codecs.open(filepath, 'rb') as f:
        raw_bytes = f.read()
    
    if raw_bytes.startswith(codecs.BOM_UTF8):
        raw_bytes = raw_bytes[len(codecs.BOM_UTF8):]
        
    try:
        content = raw_bytes.decode('utf-8')
    except Exception as e:
        return

    # Match ð or â followed by 1 to 5 characters that are either in cp1252 OR in [0x81, 0x8d, 0x8f, 0x90, 0x9d]
    valid_chars = "".join(bytes([i]).decode('cp1252') if i not in [0x81, 0x8d, 0x8f, 0x90, 0x9d] else chr(i) for i in range(256))
    
    pattern = re.compile(r'[\u00f0\u00e2][' + re.escape(valid_chars) + r']{1,5}')
    
    fixed_content = pattern.sub(replacer, content)
    
    if fixed_content != content:
        print(f"Fixed remaining mojibake in {filepath}")
        with open(filepath, 'wb') as f:
            f.write(fixed_content.encode('utf-8'))

for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith('.vue') or file.endswith('.ts'):
            fix_file(os.path.join(root, file))
