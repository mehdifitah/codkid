import codecs
import re

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Replace all the closing divs before Middle Variables with one less div
pattern = r'</div>\s*</div>\s*</div>\s*<!-- Middle: Variables Panel -->'
replacement = r'</div>\s*</div>\n\n        <!-- Middle: Variables Panel -->'

# Wait, let's just count exactly how many divs are there.
# Looking at the output:
#             </div>
#           </div>
#  
#         </div>
#  
#         <!-- Middle: Variables Panel -->
# So there are 3 closing divs.
# I want 2 closing divs.
content = re.sub(r'</div>\s*</div>\s*</div>\s*<!-- Middle: Variables Panel -->', '</div>\n          </div>\n\n        <!-- Middle: Variables Panel -->', content)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Removed extra div")
