import codecs

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# 1. Title
content = content.replace(
    "'font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',",
    "'hidden md:block font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',"
)

# 2. Extract and replace the buttons manually.
import re

def repl_help(m):
    return f'<button id="btn-help"{m.group(1)}>\n          <span class="sm:mr-1">\u2753</span><span class="hidden sm:inline"> How to Play</span>\n        </button>'

content = re.sub(r'<button id="btn-help"(.*?)>.*?How to Play\s*</button>', repl_help, content, flags=re.DOTALL)

def repl_reset(m):
    return f'<button @click="handleReset"{m.group(1)}>\n          <span class="hidden sm:inline">Reset</span><span class="sm:hidden">\U0001F504</span>\n        </button>'

content = re.sub(r'<button @click="handleReset"(.*?)>\s*Reset\s*</button>', repl_reset, content, flags=re.DOTALL)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Applied header display fixes!")
