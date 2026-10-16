import codecs

filepath = "frontend/src/coding-engine/blocks.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_blocks = """      {
        "type": "codekid_change_scene",
        "message0": "Change Scene to %1",
        "args0": [
          {
            "type": "field_dropdown",
            "name": "SCENE",
            "options": [
              ["Day", "day"],
              ["Night", "night"],
              ["Forest", "forest"],
              ["Castle", "castle"]
            ]
          }
        ],
        "previousStatement": null,
        "nextStatement": null,
        "colour": 290,
        "tooltip": "Change the background scene"
      },
      // Blank Canvas Blocks
      {
        "type": "codekid_print",
        "message0": "Print %1",
        "args0": [
          { "type": "field_input", "name": "MESSAGE", "text": "Hello" }
        ],
        "previousStatement": null,
        "nextStatement": null,
        "colour": 160,
        "tooltip": "Print to console"
      },
      {
        "type": "codekid_set_variable",
        "message0": "Set %1 to %2",
        "args0": [
          { "type": "field_input", "name": "VAR", "text": "score" },
          { "type": "field_number", "name": "VAL", "value": 0 }
        ],
        "previousStatement": null,
        "nextStatement": null,
        "colour": 330,
        "tooltip": "Set a variable"
      },
      {
        "type": "codekid_increment",
        "message0": "Increase %1 by 1",
        "args0": [
          { "type": "field_input", "name": "VAR", "text": "score" }
        ],
        "previousStatement": null,
        "nextStatement": null,
        "colour": 330,
        "tooltip": "Increase a variable"
      },"""

# Need to accurately replace `codekid_change_scene` up to `,`
start_idx = content.find('{"type": "codekid_change_scene"')
if start_idx == -1:
    start_idx = content.find('{\n        "type": "codekid_change_scene"')

end_idx = content.find(',\n\n    {\n      "type": "codekid_move"')
if start_idx != -1 and end_idx != -1:
    content = content[:start_idx] + new_blocks + content[end_idx:]
    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)
    print("Updated blocks.ts with PRINT and VARIABLES")
else:
    print("Could not find block insertion point!")
