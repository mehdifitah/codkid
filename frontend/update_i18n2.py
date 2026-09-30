import re
path = 'src/i18n.ts'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace("dashboard: 'Dashboard',", "completed_count: 'Completed',\n    dashboard: 'Dashboard',")
text = text.replace("dashboard: 'Ù„ÙˆØ­Ø© Ø§Ù„Ù‚ÙŠØ§Ø¯Ø©',", "completed_count: 'Ù…ÙƒØªÙ…Ù„',\n    dashboard: 'Ù„ÙˆØ­Ø© Ø§Ù„Ù‚ÙŠØ§Ø¯Ø©',")

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
