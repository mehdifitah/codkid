import sys

with open("database/seeders/LessonSystemSeeder.php", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace("unset($l['level_idx']);", "unset($l['level_idx']);\n            unset($l['duration']);")

with open("database/seeders/LessonSystemSeeder.php", "w", encoding="utf-8") as f:
    f.write(text)
