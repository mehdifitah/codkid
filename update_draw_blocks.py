import codecs

filepath = "frontend/src/coding-engine/blocks.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_draw_blocks = """
      // Drawing Specific Blocks
      {
        "type": "codekid_draw_move",
        "message0": "Move Forward %1 units",
        "args0": [
          { "type": "field_number", "name": "DISTANCE", "value": 100 }
        ],
        "previousStatement": null,
        "nextStatement": null,
        "colour": 230,
        "tooltip": "Move a specific distance"
      },
      {
        "type": "codekid_draw_turn",
        "message0": "Turn %1 %2 degrees",
        "args0": [
          {
            "type": "field_dropdown",
            "name": "DIRECTION",
            "options": [
              ["Right \u21BB", "RIGHT"],
              ["Left \u21BA", "LEFT"]
            ]
          },
          { "type": "field_number", "name": "ANGLE", "value": 90 }
        ],
        "previousStatement": null,
        "nextStatement": null,
        "colour": 230,
        "tooltip": "Turn a specific angle"
      },
"""

# Insert right after `codekid_pen_up`
idx = content.find('{"type": "codekid_pen_up"')
if idx == -1:
    idx = content.find('{\n        "type": "codekid_pen_up"')
end_idx = content.find('},', idx) + 2

content = content[:end_idx] + new_draw_blocks + content[end_idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated blocks.ts with drawing specific blocks")
