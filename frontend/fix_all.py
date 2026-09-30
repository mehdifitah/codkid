import os
import codecs

def fix_file(filepath):
    with codecs.open(filepath, 'rb') as f:
        raw_bytes = f.read()
    
    # Strip BOM if present
    if raw_bytes.startswith(codecs.BOM_UTF8):
        raw_bytes = raw_bytes[len(codecs.BOM_UTF8):]
        
    try:
        content = raw_bytes.decode('utf-8')
    except Exception as e:
        print(f"Error decoding {filepath}: {e}")
        return

    # Check for Mojibake (e.g., ðŸŽ¯ which is \u00f0\u0178...)
    if '\u00f0\u0178' in content:
        print(f"Mojibake found in {filepath}!")
        # Convert back to bytes using windows-1252, then decode as utf-8
        try:
            fixed_content = content.encode('windows-1252').decode('utf-8')
            content = fixed_content
            print(f"  -> Fixed Mojibake.")
        except Exception as e:
            print(f"  -> Failed to fix Mojibake: {e}")
            
    # Write back without BOM
    with open(filepath, 'wb') as f:
        f.write(content.encode('utf-8'))
        print(f"Saved {filepath} (UTF-8, No BOM)")

for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith('.vue') or file.endswith('.ts'):
            fix_file(os.path.join(root, file))

