import sys

with open("src/views/CodeGamesView.vue", "r", encoding="utf-8") as f:
    text = f.read()
    
print("🧊" in text)
print("🔄" in text)
print("🚪" in text)
