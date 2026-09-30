import re
path = 'src/i18n.ts'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

en_add = """
    missions: 'Missions',
    level_1: 'Level 1',
    explore: 'Explore',
    awards: 'Awards',
    play: 'PLAY',
    current: 'Current',
    play_and_learn: 'Play & Learn',
    'Level 1: Programming Foundations': 'Level 1: Programming Foundations',
"""
ar_add = """
    missions: 'Ø§Ù„Ù…Ù‡Ø§Ù…',
    level_1: 'Ø§Ù„Ù…Ø³ØªÙˆÙ‰ 1',
    explore: 'Ø§Ø³ØªÙƒØ´Ù ',
    awards: 'Ø§Ù„Ø¬ÙˆØ§Ø¦Ø²',
    play: 'Ø§Ù„Ø¹Ø¨',
    current: 'Ø§Ù„Ø­Ø§Ù„ÙŠ',
    play_and_learn: 'Ø§Ù„Ø¹Ø¨ ÙˆØªØ¹Ù„Ù…',
    'Level 1: Programming Foundations': 'Ø§Ù„Ù…Ø³ØªÙˆÙ‰ 1: Ø£Ø³Ø§Ø³ÙŠØ§Øª Ø§Ù„Ø¨Ø±Ù…Ø¬Ø©',
"""

text = re.sub(r"(en: \{.*?)(    dashboard:)", r"\1" + en_add + r"\2", text, flags=re.DOTALL)
text = re.sub(r"(ar: \{.*?)(    dashboard:)", r"\1" + ar_add + r"\2", text, flags=re.DOTALL)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
