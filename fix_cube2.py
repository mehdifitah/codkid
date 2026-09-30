import codecs

filepath = 'frontend/src/views/CubeCounterView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

old_str = '      <!-- Right: Programming Panel -->\n      <div class="lg:col-span-4 flex flex-col gap-6">'
new_str = '      <!-- Right: Programming Panel -->\n      <div id="cube-editor" class="lg:col-span-4 flex flex-col gap-6">'

if old_str in content:
    content = content.replace(old_str, new_str)
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
    print("Added id='cube-editor' to the Programming Area in CubeCounterView!")
else:
    print("Could not find the target string in CubeCounterView.")
