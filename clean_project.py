import codecs

filepath = 'backend/app/Models/Project.php'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

content = content.replace("        'blocks_data'\n", "")

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Cleaned up Project.php!")
