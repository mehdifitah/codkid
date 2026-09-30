import re

path = 'src/i18n.ts'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# Replace locale: 'en' with saved locale
text = text.replace("locale: 'en',", "locale: localStorage.getItem('codkid_lang') || 'en',")

# Update setLanguage
new_setLanguage = """
export function setLanguage(lang: 'en' | 'ar') {
  i18n.global.locale.value = lang
  document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr'
  document.documentElement.lang = lang
  localStorage.setItem('codkid_lang', lang)
}

// Initialize on load
setLanguage((localStorage.getItem('codkid_lang') as 'en' | 'ar') || 'en')
"""

text = re.sub(r"export function setLanguage.*?\}", new_setLanguage.strip(), text, flags=re.DOTALL)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
