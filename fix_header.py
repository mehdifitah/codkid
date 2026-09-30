import codecs
import re

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# 1. Hide absolute title on mobile
title_pattern = r"('font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',)"
content = re.sub(title_pattern, r"'hidden md:block font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',", content)

# 2. Fix the How to Play button text
help_btn_pattern = r'<span class="mr-1">.*?</span> How to Play'
help_btn_new = r'<span class="sm:mr-1">\U00002753</span><span class="hidden sm:inline"> How to Play</span>'
content = re.sub(help_btn_pattern, help_btn_new, content)

# 3. Fix the Reset button text
reset_btn_pattern = r'Reset\s*</button>'
reset_btn_new = r'<span class="hidden sm:inline">Reset</span><span class="sm:hidden">\U0001F504</span>\n        </button>'
content = re.sub(reset_btn_pattern, reset_btn_new, content)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Applied header display fixes!")
