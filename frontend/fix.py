import os
import codecs

def fix_mojibake(filepath):
    try:
        with codecs.open(filepath, 'r', 'utf-8') as f:
            content = f.read()
        
        # Reverse the mojibake: encode to cp1252, then decode as utf-8
        try:
            fixed_content = content.encode('cp1252').decode('utf-8')
        except Exception as e:
            # Maybe not all characters are strictly cp1252 convertible, use latin-1
            fixed_content = content.encode('windows-1252', errors='ignore').decode('utf-8', errors='ignore')
            
        with codecs.open(filepath, 'w', 'utf-8') as f:
            f.write(fixed_content)
        print(f"Fixed {filepath}")
    except Exception as e:
        print(f"Error on {filepath}: {e}")

fix_mojibake("src/views/CubeCounterView.vue")
