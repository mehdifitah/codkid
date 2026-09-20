import sys

with open("src/views/HomeView.vue", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace("          <WowBackground />\n\n    <!-- Navigation -->", "          <WowBackground />\n    </div>\n\n    <!-- Navigation -->")

with open("src/views/HomeView.vue", "w", encoding="utf-8") as f:
    f.write(text)
