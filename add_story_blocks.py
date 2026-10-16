import codecs

filepath = "frontend/src/coding-engine/blocks.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_blocks = """    {
      "type": "codekid_show",
      "message0": "Show Character %1",
      "args0": [
        {
          "type": "field_input",
          "name": "CHARACTER",
          "text": "Luna"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 290,
      "tooltip": "Shows a character on the stage."
    },
    {
      "type": "codekid_hide",
      "message0": "Hide Character %1",
      "args0": [
        {
          "type": "field_input",
          "name": "CHARACTER",
          "text": "Luna"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 290,
      "tooltip": "Hides a character."
    },
    {
      "type": "codekid_say_character",
      "message0": "Character %1 says %2",
      "args0": [
        {
          "type": "field_input",
          "name": "CHARACTER",
          "text": "Luna"
        },
        {
          "type": "field_input",
          "name": "MESSAGE",
          "text": "Hello!"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 290,
      "tooltip": "Makes a specific character say something."
    },
    {
      "type": "codekid_wait",
      "message0": "Wait %1 seconds",
      "args0": [
        {
          "type": "field_number",
          "name": "SECONDS",
          "value": 1,
          "min": 1
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 120,
      "tooltip": "Pauses the story."
    },
    {
      "type": "codekid_ask",
      "message0": "Ask %1 Option 1: %2 Option 2: %3 Save to %4",
      "args0": [
        {
          "type": "field_input",
          "name": "QUESTION",
          "text": "Where should we go?"
        },
        {
          "type": "field_input",
          "name": "OPT1",
          "text": "Forest"
        },
        {
          "type": "field_input",
          "name": "OPT2",
          "text": "Castle"
        },
        {
          "type": "field_input",
          "name": "VAR",
          "text": "choice"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 210,
      "tooltip": "Asks a question with choices and saves the answer (1 or 2) to a variable."
    },"""

# insert before codekid_say
idx = content.find('{"type":"codekid_say"')
if idx == -1:
    idx = content.find('{\n      "type": "codekid_say"')

content = content[:idx] + new_blocks + "\n" + content[idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("blocks.ts updated with story blocks")
