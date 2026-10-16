import codecs
import re

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Emojis were corrupted. We will replace the corrupted lines.
# We'll use regex to find the button labels and replace them safely using unicode escapes.

replacements = [
    (r'>[^<]*Help\s*</button>', '>\u2753 Help</button>'),
    (r'>[^<]*Save\s*</button>', '>\U0001F4BE Save</button>'),
    (r'>[^<]*Set Start\s*</button>', '>\U0001F916 Set Start</button>'),
    (r'>[^<]*Set Goal\s*</button>', '>\U0001F6A9 Set Goal</button>'),
    (r'>[^<]*Add Wall\s*</button>', '>\U0001F9F1 Add Wall</button>'),
    (r'>[^<]*Erase\s*</button>', '>\U0001F9F9 Erase</button>'),
    (r'>[^<]*You reached the goal!\s*</div>', '>\U0001F389 You reached the goal!</div>'),
    (r'class="text-5xl filter drop-shadow-md block">[^<]*</span>', 'class="text-5xl filter drop-shadow-md block">\U0001F916</span>'),
    (r'class="absolute inset-0 flex items-center justify-center text-4xl drop-shadow-md">\s*[^<]*\s*</div>', 'class="absolute inset-0 flex items-center justify-center text-4xl drop-shadow-md">\n                    \U0001F6A9\n                  </div>'),
    (r'<span v-if="theme === \'kids\'">[^<]*</span>', '<span v-if="theme === \'kids\'">\U0001F9F1</span>'),
    (r'>[^<]*Execute\s*</button>', '>\u25B6 Execute</button>'),
    (r'>[^<]*Stop\s*</button>', '>\u23F9 Stop</button>'),
    (r'>[^<]*Reset\s*</button>', '>\u21BB Reset</button>'),
    (r'<li>Place the robot [^<]*\.</li>', '<li>Place the robot \U0001F916.</li>'),
    (r'<li>Place the goal [^<]*\.</li>', '<li>Place the goal \U0001F6A9.</li>')
]

for pattern, repl in replacements:
    content = re.sub(pattern, repl, content)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Mojibake fixed!")
