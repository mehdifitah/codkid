import codecs

filepath = "frontend/src/coding-engine/blocks.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_block = """      {
        "type": "codekid_if_else",
        "message0": "If path is clear %1 %2 Else %3 %4",
        "args0": [
          { "type": "input_dummy" },
          { "type": "input_statement", "name": "DO" },
          { "type": "input_dummy" },
          { "type": "input_statement", "name": "ELSE" }
        ],
        "previousStatement": null,
        "nextStatement": null,
        "colour": 210,
        "tooltip": "Executes the first blocks if the path ahead is clear, otherwise executes the second blocks."
      },"""

# insert after codekid_if
idx = content.find('"type": "codekid_if"')
end_idx = content.find('},', idx) + 2

content = content[:end_idx] + "\n" + new_block + content[end_idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Added codekid_if_else to blocks.ts")
