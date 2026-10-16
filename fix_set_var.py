import codecs

filepath = 'backend/database/seeders/LessonSystemSeeder.php'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

content = content.replace('"SET_VAR"', '"SET_VARIABLE"').replace('"var":', '"variable":')

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Fixed SET_VARIABLE in seeder!")
