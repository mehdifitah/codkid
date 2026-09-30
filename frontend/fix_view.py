import codecs

filepath = 'src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

import re
new_content = re.sub(
    r'engine\.loadProgram\(commands\)\s*engineState\.value\.status = \'RUNNING\'\s*updateEvents\(\)', 
    r'engine.loadProgram(commands)\n  updateEvents()', 
    content, 
    flags=re.DOTALL
)

if new_content != content:
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(new_content)
    print("Replaced successfully")
else:
    print("Could not find match")
