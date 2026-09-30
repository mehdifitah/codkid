import re

path = "src/i18n.ts"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# The first xp is at `resume_module: 'Resume Module',\n    xp: 'XP',`
# The second xp is at `explore_more: 'Explore More',\n    xp: 'XP',`
text = text.replace("    explore_more: 'Explore More',\n    xp: 'XP',", "    explore_more: 'Explore More',")
text = text.replace("    explore_more: 'استكشف المزيد',\n    xp: 'نقاط الخبرة',", "    explore_more: 'استكشف المزيد',")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)
