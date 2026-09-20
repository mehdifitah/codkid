import sys
import re

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    text = f.read()

# Add useRoute
if "useRoute" not in text:
    text = text.replace("useRouter } from 'vue-router'", "useRouter, useRoute } from 'vue-router'")

# Add isFullScreenApp logic
if "const isFullScreenApp" not in text:
    logic = """
const { t, locale } = useI18n()
const route = useRoute()

const isFullScreenApp = computed(() => {
  return ['cubeCounter', 'loopRunner', 'ifGate', 'codeLab', 'projectEditor'].includes(route.name as string)
})
"""
    text = text.replace("const { t, locale } = useI18n()", logic)

# Hide header if isFullScreenApp
text = text.replace('<header :class="[', '<header v-if="!isFullScreenApp" :class="[')

# Modify main tag class
old_main = '<main class="flex-1 overflow-y-auto pb-64 pt-4 px-6 hide-scrollbar relative z-10">'
new_main = '<main :class="[\'relative z-10 transition-all duration-300\', isFullScreenApp ? \'flex-1 overflow-hidden\' : \'flex-1 overflow-y-auto pb-64 pt-4 px-6 hide-scrollbar\']">'
text = text.replace(old_main, new_main)

# Hide nav if isFullScreenApp
old_nav = '<nav class="absolute bottom-6'
new_nav = '<nav v-if="!isFullScreenApp" class="absolute bottom-6'
text = text.replace(old_nav, new_nav)

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.write(text)
