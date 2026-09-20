import sys
import re

with open("src/views/CodeGamesView.vue", "r", encoding="utf-8") as f:
    text = f.read()

# The corrupted emojis in utf-8 read
# ðŸ”„ = 🔄
# ðŸšª = 🚪
# Note: we can just match the block structure.

import re

# Fix Loop Runner
text = re.sub(r'(<div class="h-16 w-16 bg-orange-100 text-orange-600 rounded-2xl flex items-center justify-center text-4xl shadow-inner">\s*)([^<]*)(\s*</div>)', r'\1🔄\3', text)

# Fix If Gate
text = re.sub(r'(<div class="h-16 w-16 bg-indigo-100 text-indigo-600 rounded-2xl flex items-center justify-center text-4xl shadow-inner">\s*)([^<]*)(\s*</div>)', r'\1🚪\3', text)

with open("src/views/CodeGamesView.vue", "w", encoding="utf-8") as f:
    f.write(text)
