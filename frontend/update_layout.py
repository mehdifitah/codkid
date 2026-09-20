import sys

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
skip = False
for line in lines:
    if "<!-- AWESOME WOW BACKGROUND FOR KIDS THEME -->" in line:
        skip = True
        new_lines.append("      <!-- AWESOME WOW BACKGROUND FOR KIDS THEME -->\n")
        new_lines.append("      <WowBackground v-if=\"theme === 'kids'\" />\n")
        
    if skip and '<header :class="[' in line:
        skip = False
        
    if not skip:
        new_lines.append(line)

# Add the import statement
final_content = "".join(new_lines)
final_content = final_content.replace("<script setup lang=\"ts\">", "<script setup lang=\"ts\">\nimport WowBackground from '../components/WowBackground.vue'")

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.write(final_content)
