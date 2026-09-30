import codecs
import re

filepath = 'frontend/src/views/LoopRunnerView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Locate the robot closing div and the start of the bad TutorialOverlay
# The bad block starts at "              \n    <TutorialOverlay " and ends at "  </div>\n</template>\n"
# BUT we want to replace it with "                </div>\n              </template>\n"

pattern = r'                  >\n\s*🤖\n\s*</div>\s*<TutorialOverlay.*?</div>\n</template>'
replacement = r'                  >\n                    🤖\n                  </div>\n                </div>\n              </template>'

if re.search(pattern, content, flags=re.DOTALL):
    content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    print("Fixed corrupted HTML!")
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
else:
    print("Pattern not found!")

