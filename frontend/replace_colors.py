import sys

# Replacements for StudentLayout.vue
replacements_layout = {
    'from-[#1b686e]': 'from-[#22576b]', # Weak dark cyan
    'to-[#0a2e3f]': 'to-[#0b1f2b]',     # Weak darker cyan
    'bg-[#559a9a]': 'bg-[#4b8499]',     # Nav dropdown
    'border-[#6ab9b7]': 'border-[#6ba3b8]', # Nav dropdown border
    'text-[#1b686e]': 'text-[#1d4f61]',     # Text avatar
    'from-[#c8f1e5]': 'from-[#c3e6ed]',     # Avatar gradient
    'to-[#a2e8da]': 'to-[#96cdd9]',         # Avatar gradient
    'bg-[#154c59]': 'bg-[#184554]',         # Bottom nav bg
    'border-[#266b7a]': 'border-[#265e70]', # Bottom nav border
    'bg-[#6ab9b7]': 'bg-[#6ba3b8]',
    'text-[#a2e8da]': 'text-[#9ad1de]',
    'rgba(162,232,218': 'rgba(154,209,222', # Foreground shadow
    'text-[#6ab9b7]': 'text-[#6ba3b8]',
    'rgba(106,185,183': 'rgba(107,163,184',
    'text-[#c8f1e5]': 'text-[#c3e6ed]',
    'rgba(200,241,229': 'rgba(195,230,237',
    'bg-teal-400': 'bg-cyan-600',
    'fill="#a2e8da"': 'fill="#9ad1de"',
    'fill="#6ab9b7"': 'fill="#6ba3b8"',
}

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    layout_content = f.read()

for old, new in replacements_layout.items():
    layout_content = layout_content.replace(old, new)

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.write(layout_content)


# Replacements for DashboardView.vue
replacements_dashboard = {
    'bg-[#154c59]': 'bg-[#184554]',
    'border-[#2b8694]': 'border-[#29718a]',
    'bg-[#36b2a4]': 'bg-[#3b9aad]',
    'border-[#6ab9b7]': 'border-[#6ba3b8]',
    'text-[#6ab9b7]': 'text-[#6ba3b8]',
    'text-[#c8f1e5]': 'text-[#c3e6ed]',
    'bg-[#247b85]': 'bg-[#266b80]',
    'border-[#36b2a4]': 'border-[#3b9aad]',
    'hover:bg-[#1a5b6b]': 'hover:bg-[#1f5263]',
}

with open("src/views/DashboardView.vue", "r", encoding="utf-8") as f:
    dash_content = f.read()

for old, new in replacements_dashboard.items():
    dash_content = dash_content.replace(old, new)

with open("src/views/DashboardView.vue", "w", encoding="utf-8") as f:
    f.write(dash_content)

print("Colors successfully updated to weak cyan")
