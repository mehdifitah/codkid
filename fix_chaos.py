import codecs

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Find the exact string and remove the extra </div>
bad_str = """          </div>

        </div>

        <!-- Middle: Variables Panel -->"""

good_str = """          </div>

        <!-- Middle: Variables Panel -->"""

if bad_str in content:
    content = content.replace(bad_str, good_str)
else:
    print("WARNING: bad_str not found!")

# While we're at it, let's fix the obstacles rendering emoji!
# User asked "and also there is no obstacles" which probably means they want the brick emoji back!
# In the cells loop:
obstacle_span = """<!-- Target -->
                          <span v-if="world.target.x === x-1 && world.target.y === y-1" class="drop-shadow-md z-0">\U0001F3AF</span>"""

obstacle_span_new = """<!-- Obstacle emoji -->
                          <span v-if="isObstacle(x-1, y-1)" class="drop-shadow-md z-0">\U0001F9F1</span>

                          <!-- Target -->
                          <span v-if="world.target.x === x-1 && world.target.y === y-1" class="drop-shadow-md z-0">\U0001F3AF</span>"""
content = content.replace(obstacle_span, obstacle_span_new)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Fixed layout chaos and added obstacle emoji")
