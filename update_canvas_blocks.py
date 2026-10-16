import codecs

filepath = "frontend/src/coding-engine/blocks.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_blocks = """
    {
      "type": "codekid_move_object",
      "message0": "Move %1 by X: %2 Y: %3",
      "args0": [
        { "type": "field_input", "name": "OBJECT", "text": "hero" },
        { "type": "field_number", "name": "DX", "value": 10 },
        { "type": "field_number", "name": "DY", "value": 0 }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 230,
      "tooltip": "Moves an object."
    },
    {
      "type": "codekid_show_object",
      "message0": "Show %1",
      "args0": [
        { "type": "field_input", "name": "OBJECT", "text": "coin1" }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 290,
      "tooltip": "Shows an object."
    },
    {
      "type": "codekid_hide_object",
      "message0": "Hide %1",
      "args0": [
        { "type": "field_input", "name": "OBJECT", "text": "coin1" }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 290,
      "tooltip": "Hides an object."
    },
    {
      "type": "codekid_touching",
      "message0": "%1 touching %2?",
      "args0": [
        { "type": "field_input", "name": "OBJ1", "text": "hero" },
        { "type": "field_input", "name": "OBJ2", "text": "coin1" }
      ],
      "output": "Boolean",
      "colour": 210,
      "tooltip": "Checks if two objects are touching."
    },
    {
      "type": "codekid_show_score",
      "message0": "Show Score: %1",
      "args0": [
        { "type": "field_input", "name": "SCORE_VAR", "text": "score" }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 330,
      "tooltip": "Updates the score display with a variable or number."
    },"""

# insert after the array opening
idx = content.find("export const blockDefinitions = [") + len("export const blockDefinitions = [")
content = content[:idx] + new_blocks + content[idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("blocks.ts updated with Blank Canvas blocks")
