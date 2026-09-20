import sys

with open("src/views/DashboardView.vue", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('  </div>\n</template>', '    <div class="h-40 w-full shrink-0"></div>\n  </div>\n</template>')

with open("src/views/DashboardView.vue", "w", encoding="utf-8") as f:
    f.write(text)
