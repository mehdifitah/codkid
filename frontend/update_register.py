import sys
import re

with open("src/views/RegisterView.vue", "r", encoding="utf-8") as f:
    text = f.read()

# Replace main background
text = text.replace('bg-gradient-to-br from-indigo-100 via-purple-50 to-pink-100', 'bg-gradient-to-b from-[#22576b] to-[#0b1f2b]')

# Replace logo text color
text = text.replace('text-slate-900 drop-shadow-sm', 'text-slate-100 drop-shadow-lg')

# Replace the decorative background elements with WowBackground
old_decor = """    <!-- Decorative background elements -->
    <div class="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-blue-400 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-blob"></div>
    <div class="absolute top-[-10%] right-[-10%] w-[40%] h-[40%] bg-indigo-400 rounded-full mix-blend-multiply filter blur-3xl opacity-30 animate-blob animation-delay-2000"></div>"""

new_decor = """    <!-- Wow Background -->
    <WowBackground />"""

text = text.replace(old_decor, new_decor)

# Add WowBackground import
text = text.replace('<script setup lang="ts">', '<script setup lang="ts">\nimport WowBackground from \'../components/WowBackground.vue\'')

with open("src/views/RegisterView.vue", "w", encoding="utf-8") as f:
    f.write(text)
