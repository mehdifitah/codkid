import codecs

filepath = 'backend/database/seeders/LessonSystemSeeder.php'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Fix syntax by wrapping json dumps with json_decode('...', true)
import re
content = re.sub(r'\$kids_levels = \[([^;]+)\];', r'$kids_levels = json_decode(\'[\1]\', true);', content)
content = re.sub(r'\$kids_lessons = \[([^;]+)\];', r'$kids_lessons = json_decode(\'[\1]\', true);', content)
content = re.sub(r'\$teens_levels = \[([^;]+)\];', r'$teens_levels = json_decode(\'[\1]\', true);', content)
content = re.sub(r'\$teens_lessons = \[([^;]+)\];', r'$teens_lessons = json_decode(\'[\1]\', true);', content)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Fixed LessonSystemSeeder syntax!")
