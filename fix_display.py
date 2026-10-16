import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# 1. Fix justify-center causing vertical cropping
old_preview_container = """      <!-- Right/Top: Output Preview (Maze/Story/Draw/Free) -->
      <div :class="[
        'lg:w-[45%] lg:order-2 flex-col items-center justify-center p-2 sm:p-4 relative w-full h-full shrink-0 overflow-y-auto',
        activeTab === 'preview' ? 'flex' : 'hidden lg:flex',"""

new_preview_container = """      <!-- Right/Top: Output Preview (Maze/Story/Draw/Free) -->
      <div :class="[
        'lg:w-[45%] lg:order-2 flex-col items-center justify-start p-2 sm:p-4 relative w-full h-full shrink-0 overflow-y-auto',
        activeTab === 'preview' ? 'flex' : 'hidden lg:flex',"""

content = content.replace(old_preview_container, new_preview_container)

# 2. Fix robot centering
old_robot = """                     <div v-if="engineState?.position.x === x-1 && engineState?.position.y === y-1"
                          class="absolute transition-all duration-300 z-30 drop-shadow-xl"
                          :style="{ transform: getRotation(engineState.direction) }">"""

new_robot = """                     <div v-if="engineState?.position.x === x-1 && engineState?.position.y === y-1"
                          class="absolute inset-0 flex items-center justify-center transition-all duration-300 z-30 drop-shadow-xl"
                          :style="{ transform: getRotation(engineState.direction) }">"""

content = content.replace(old_robot, new_robot)

# 3. Add my-auto to the components inside so they are still vertically centered if there is extra space
content = content.replace(
    '<!-- MAZE BUILDER PREVIEW -->',
    '<!-- MAZE BUILDER PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">'
)
content = content.replace(
    '<!-- DRAWING APP PREVIEW -->',
    '</div>\n        <!-- DRAWING APP PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">'
)
content = content.replace(
    '<!-- INTERACTIVE STORY PREVIEW -->',
    '</div>\n        <!-- INTERACTIVE STORY PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">'
)
content = content.replace(
    '<!-- BLANK CANVAS PREVIEW -->',
    '</div>\n        <!-- BLANK CANVAS PREVIEW -->\n        <div class="my-auto w-full flex flex-col items-center">'
)
content = content.replace(
    '<!-- Global Feedback Banners -->',
    '</div>\n        <!-- Global Feedback Banners -->'
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Fixed layout issues")
