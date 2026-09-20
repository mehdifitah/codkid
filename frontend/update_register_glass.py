import sys
import re

with open("src/views/RegisterView.vue", "r", encoding="utf-8") as f:
    text = f.read()

# Make main container dark cyan glass
text = text.replace('bg-white/80 backdrop-blur-xl p-8 rounded-[2rem] shadow-[0_8px_30px_rgb(0,0,0,0.04)] border border-white',
                    'bg-[#184554]/60 backdrop-blur-xl p-8 rounded-[2.5rem] shadow-xl border-t-2 border-[#29718a]')

# Update headers and text inside the form
text = text.replace('text-slate-900', 'text-white')
text = text.replace('text-slate-800', 'text-white')
text = text.replace('text-slate-700', 'text-[#c3e6ed]')
text = text.replace('text-slate-500', 'text-[#9ad1de]')
text = text.replace('text-slate-400', 'text-[#6ba3b8]')
text = text.replace('text-blue-600', 'text-[#ffb47b]')
text = text.replace('hover:text-blue-700', 'hover:text-[#ff7e60]')

# Update the option buttons (7-10 and 11-14 cards)
text = text.replace('bg-white hover:bg-sky-50 border-2 border-slate-100 hover:border-sky-300',
                    'bg-[#0b1f2b]/50 hover:bg-[#184554] border-2 border-[#29718a]/50 hover:border-[#6ba3b8]')
text = text.replace('bg-white hover:bg-indigo-50 border-2 border-slate-100 hover:border-indigo-300',
                    'bg-[#0b1f2b]/50 hover:bg-[#184554] border-2 border-[#29718a]/50 hover:border-[#6ba3b8]')

# Update inputs
text = text.replace('bg-slate-50 border border-slate-200', 'bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white')
text = text.replace('focus:bg-white', 'focus:bg-[#184554]')
text = text.replace('focus:ring-blue-500', 'focus:ring-[#6ba3b8]')

# Form submit button
text = text.replace('bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500',
                    'bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:from-[#ffc496] hover:to-[#ff9177]')
text = text.replace('focus:ring-blue-300 shadow-indigo-500/30', 'focus:ring-orange-300 shadow-orange-500/30')

with open("src/views/RegisterView.vue", "w", encoding="utf-8") as f:
    f.write(text)
