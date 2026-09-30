import codecs
filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# The error is at the end of the template where there are too many </div>
# Let's find the closing </template> and remove the </div> right before it.
import re
content = re.sub(r'</div>\s*</template>', '</template>', content)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Removed extra </div>")
