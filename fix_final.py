import codecs
import re
content = codecs.open('frontend/src/views/CodeLabView.vue', 'r', 'utf-8').read()
content = re.sub(r'<option :value=\"800\">.*?</option>', '<option :value=\"800\">\U0001F422 Slow</option>', content)
content = re.sub(r'<option :value=\"400\">.*?</option>', '<option :value=\"400\">\U0001F6B6 Normal</option>', content)
content = re.sub(r'<option :value=\"150\">.*?</option>', '<option :value=\"150\">\U0001F680 Fast</option>', content)
codecs.open('frontend/src/views/CodeLabView.vue', 'w', 'utf-8').write(content)
