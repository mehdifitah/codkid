import sys

with open("src/views/HomeView.vue", "r", encoding="utf-8") as f:
    text = f.read()

start_marker = "<!-- Ambient Glowing Orbs -->"
end_marker = "<!-- Navigation -->"

if start_marker in text and end_marker in text:
    before = text.split(start_marker)[0]
    after = end_marker + text.split(end_marker)[1]
    
    # We also need to remove the wrapper div that has inset-0
    # Let's just do a simple replacement
    new_text = before + "    <WowBackground />\n\n    " + after
    
    # add import
    if "import WowBackground" not in new_text:
        new_text = new_text.replace("<script setup lang=\"ts\">", "<script setup lang=\"ts\">\nimport WowBackground from '../components/WowBackground.vue'")
        
    with open("src/views/HomeView.vue", "w", encoding="utf-8") as f:
        f.write(new_text)
