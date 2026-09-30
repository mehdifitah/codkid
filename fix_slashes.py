import codecs

filepath = 'frontend/src/views/LoopRunnerView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

content = content.replace(r"\'RUNNING\'", "'RUNNING'")

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Removed invalid backslashes from LoopRunnerView!")
