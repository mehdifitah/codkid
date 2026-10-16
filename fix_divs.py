import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Undo the previous replacements
content = content.replace('<!-- MAZE BUILDER PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">', '<!-- MAZE BUILDER PREVIEW -->')
content = content.replace('</div>\n        <!-- DRAWING APP PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">', '<!-- DRAWING APP PREVIEW -->')
content = content.replace('</div>\n        <!-- INTERACTIVE STORY PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">', '<!-- INTERACTIVE STORY PREVIEW -->')
content = content.replace('</div>\n        <!-- BLANK CANVAS PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">', '<!-- BLANK CANVAS PREVIEW -->')
content = content.replace('</div>\n        <!-- Global Feedback Banners -->', '<!-- Global Feedback Banners -->')

# Now inject it INSIDE the template blocks!
content = content.replace(
    "<template v-if=\"project?.project_type === 'maze'\">",
    "<template v-if=\"project?.project_type === 'maze'\">\n          <div class=\"my-auto w-full flex flex-col items-center\">"
)
content = content.replace(
    "<template v-else-if=\"project?.project_type === 'draw'\">",
    "</div>\n        </template>\n\n        <!-- DRAWING APP PREVIEW -->\n        <template v-else-if=\"project?.project_type === 'draw'\">\n          <div class=\"my-auto w-full flex flex-col items-center\">"
)
content = content.replace(
    "<template v-else-if=\"project?.project_type === 'story'\">",
    "</div>\n        </template>\n\n        <!-- INTERACTIVE STORY PREVIEW -->\n        <template v-else-if=\"project?.project_type === 'story'\">\n          <div class=\"my-auto w-full flex flex-col items-center\">"
)
content = content.replace(
    "<template v-else>",
    "</div>\n        </template>\n\n        <!-- BLANK CANVAS PREVIEW -->\n        <template v-else>\n          <div class=\"my-auto w-full flex flex-col items-center\">"
)

# And finally close the last one before Global Feedback Banners
content = content.replace(
    "<!-- Global Feedback Banners -->",
    "</div>\n        </template>\n\n        <!-- Global Feedback Banners -->"
)

# But wait, I replaced the original `</template>` tags. I should remove them first so I don't have duplicates!
