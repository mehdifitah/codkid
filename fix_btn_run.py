import codecs
import re

filepath = 'frontend/src/views/LoopRunnerView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

pattern = r'<button @click="runFull\(\)" :disabled="gameState\?\.status === \'RUNNING\'"'
replacement = r'<button id="btn-run" @click="runFull()" :disabled="gameState?.status === \'RUNNING\'"'

if re.search(pattern, content):
    content = re.sub(pattern, replacement, content)
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
    print("Added id='btn-run' to the RUN button!")
else:
    print("Pattern not found!")

