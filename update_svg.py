import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_svg = """            <svg class="absolute inset-0 w-full h-full pointer-events-none z-10" viewBox="0 0 100 100" preserveAspectRatio="none">
              <line v-for="(line, idx) in engineState?.drawnLines" :key="idx"
                    :x1="(line.x1 / world.width) * 100 + (50 / world.width)" 
                    :y1="(line.y1 / world.height) * 100 + (50 / world.height)" 
                    :x2="(line.x2 / world.width) * 100 + (50 / world.width)" 
                    :y2="(line.y2 / world.height) * 100 + (50 / world.height)" 
                    :stroke="line.color || '#3b82f6'" stroke-width="2" stroke-linecap="round" />
            </svg>
            <!-- Turtle Cursor -->
            <div class="absolute transition-all duration-300 z-20"
                 :style="{ 
                   left: `${(engineState?.position.x / world.width) * 100 + (50 / world.width)}%`,
                   top: `${(engineState?.position.y / world.height) * 100 + (50 / world.height)}%`,
                   transform: `translate(-50%, -50%) ${getRotation(engineState?.direction)}`
                 }">"""

new_svg = """            <svg class="absolute inset-0 w-full h-full pointer-events-none z-10" viewBox="0 0 100 100" preserveAspectRatio="none">
              <line v-for="(line, idx) in engineState?.drawnLines" :key="idx"
                    :x1="(line.x1 / world.width) * 100" 
                    :y1="(line.y1 / world.height) * 100" 
                    :x2="(line.x2 / world.width) * 100" 
                    :y2="(line.y2 / world.height) * 100" 
                    :stroke="line.color || '#3b82f6'" stroke-width="1" stroke-linecap="round" />
            </svg>
            <!-- Turtle Cursor -->
            <div class="absolute transition-all duration-300 z-20"
                 :style="{ 
                   left: `${(engineState?.position.x / world.width) * 100}%`,
                   top: `${(engineState?.position.y / world.height) * 100}%`,
                   transform: `translate(-50%, -50%) rotate(${(engineState?.angle || 0)}deg)`
                 }">"""

content = content.replace(old_svg, new_svg)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated Drawing App SVG and Turtle transforms")
