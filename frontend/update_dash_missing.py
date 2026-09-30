import re
path = 'src/views/DashboardView.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace(">Missions<", ">{{ $t('missions') }}<")
text = text.replace(">Level 1<", ">{{ $t('level_1') }}<")
text = text.replace(">Explore<", ">{{ $t('explore') }}<")
text = text.replace(">Games<", ">{{ $t('games') }}<")
text = text.replace(">Projects<", ">{{ $t('projects') }}<")
text = text.replace(">Challenges<", ">{{ $t('challenges') }}<")
text = text.replace(">Awards<", ">{{ $t('awards') }}<")
text = text.replace(">PLAY<", ">{{ $t('play') }}<")
text = text.replace(">Current:<", ">{{ $t('current') }}:<")
text = text.replace("Play & Learn &rarr;", "{{ $t('play_and_learn') }} &rarr;")
text = text.replace("currentLevel.value?.name", "t(currentLevel.value?.name)")

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
