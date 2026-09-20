import sys

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace("import { RouterLink, RouterView, useRouter } from 'vue-router'", 
                    "import { RouterLink, RouterView, useRouter, useRoute } from 'vue-router'")

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.write(text)
