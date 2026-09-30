import codecs
import re

# 1. Update CodeLabView.vue
vue_path = 'frontend/src/views/CodeLabView.vue'
with codecs.open(vue_path, 'r', 'utf-8') as f:
    content = f.read()

# Generate the obstacles
width = 6
height = 5
path = [(0,2), (1,2), (1,1), (2,1), (3,1), (3,2), (3,3), (4,3), (5,3), (5,2)]
obstacles = []
for x in range(width):
    for y in range(height):
        if (x, y) not in path:
            obstacles.append(f"{{x: {x}, y: {y}}}")

obstacles_str = "obstacles: [" + ", ".join(obstacles) + "],"

# Find the defaultWorld declaration
pattern = r'const defaultWorld: World = \{.*?collectibles: \[\]\n\}'

new_world = f"""const defaultWorld: World = {{
  width: {width}, height: {height},
  playerStart: {{ x: 0, y: 2 }},
  playerStartDirection: 'EAST',
  target: {{ x: 5, y: 2 }},
  {obstacles_str}
  collectibles: []
}}"""

content = re.sub(pattern, new_world, content, flags=re.DOTALL)

with codecs.open(vue_path, 'w', 'utf-8') as f:
    f.write(content)

# 2. Update CodeLabMissionsSeeder.php
seeder_path = 'backend/database/seeders/CodeLabMissionsSeeder.php'
with codecs.open(seeder_path, 'r', 'utf-8') as f:
    seeder_content = f.read()

seeder_content = re.sub(r"'goal' => json_encode\(\['x' => \d+, 'y' => \d+\]\)", "'goal' => json_encode(['x' => 5, 'y' => 2])", seeder_content)
seeder_content = re.sub(r"'initial_world' => json_encode\(\['x' => \d+, 'y' => \d+, 'dir' => 'EAST'\]\)", "'initial_world' => json_encode(['x' => 0, 'y' => 2, 'dir' => 'EAST'])", seeder_content)
# Also change description to reflect the maze
seeder_content = seeder_content.replace("'description' => 'Move Robo to the flag.',", "'description' => 'Navigate the winding path to reach the flag!',")

with codecs.open(seeder_path, 'w', 'utf-8') as f:
    f.write(seeder_content)

print("Updated map to 6x5 maze")
