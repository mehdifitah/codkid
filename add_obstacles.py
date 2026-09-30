import codecs
filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

bad_obstacles = "obstacles: [],"
good_obstacles = "obstacles: [{x: 1, y: 0}, {x: 1, y: 2}, {x: 3, y: 0}, {x: 3, y: 2}],"
content = content.replace(bad_obstacles, good_obstacles)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Added obstacles back to defaultWorld")
