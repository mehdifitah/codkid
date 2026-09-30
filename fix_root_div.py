import codecs
filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

content = content.replace('  </template>', '  </div>\n</template>')

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Added missing root </div>")
