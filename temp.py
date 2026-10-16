import json
import codecs

with codecs.open('backend/database/seeders/LessonSystemSeeder.php', 'r', 'utf-8') as f:
    content = f.read()

# We need to change the generated lines to:
# $kids_levels = json_decode(<<<EOT
# [...]
# EOT, true);

def fix_json_array(varname):
    # Find the line
    global content
    import re
    # We will just rewrite the python script and run it
