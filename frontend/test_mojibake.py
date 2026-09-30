import os
import codecs

with codecs.open("src/views/CubeCounterView.vue", 'r', 'utf-8') as f:
    content = f.read()

for i, line in enumerate(content.split('\n')):
    if 'Great job' in line:
        print("Original:", repr(line))
        encoded = line.encode('windows-1252', errors='replace')
        print("Encoded win-1252:", repr(encoded))
        try:
            decoded = encoded.decode('utf-8')
            print("Decoded utf-8:", repr(decoded))
        except Exception as e:
            print("Error decoding:", e)
