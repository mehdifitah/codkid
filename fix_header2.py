import codecs

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# 1. Hide absolute title on mobile
content = content.replace(
    "'font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',",
    "'hidden md:block font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',"
)

# 2. Fix the How to Play button text
# We know the exact string contains mojibake in the shell, but it's proper UTF-8 in the file.
# Let's just find "How to Play" and replace the whole button internals.
import re
content = re.sub(
    r'<button id="btn-help"(.*?)>.*?How to Play\s*</button>',
    r'<button id="btn-help"\1>\n          <span class="sm:mr-1">\u2753</span><span class="hidden sm:inline"> How to Play</span>\n        </button>',
    content,
    flags=re.DOTALL
)

# 3. Fix the Reset button text
content = re.sub(
    r'<button @click="handleReset"(.*?)>\s*Reset\s*</button>',
    r'<button @click="handleReset"\1>\n          <span class="hidden sm:inline">Reset</span><span class="sm:hidden">\U0001F504</span>\n        </button>',
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Applied header display fixes!")
