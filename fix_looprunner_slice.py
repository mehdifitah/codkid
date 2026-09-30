import codecs

filepath = 'frontend/src/views/LoopRunnerView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

idx1 = content.find('<TutorialOverlay')
idx2 = content.find('</template>', idx1)

if idx1 != -1 and idx2 != -1:
    # We want to replace everything from idx1 up to idx2 + len('</template>')
    # with the correct closing tags for the grid cell.
    before = content[:idx1]
    after = content[idx2 + len('</template>'):]
    
    replacement = "                </div>\n              </template>"
    
    # We must also ensure the last </div> before idx1 is correctly spaced
    content = before.rstrip() + '\n' + replacement + '\n' + after.lstrip()
    
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
    print("Fixed corrupted HTML by slicing!")
else:
    print("Not found.")
