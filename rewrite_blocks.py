import codecs

filepath = "frontend/src/coding-engine/blocks.ts"
content = """import * as Blockly from 'blockly/core'

export const defineBlocks = () => {
  Blockly.defineBlocksWithJsonArray([
    {
      "type": "codekid_move",
      "message0": "Move Forward",
      "previousStatement": null,
      "nextStatement": null,
      "colour": 230,
      "tooltip": "Moves the character forward one step.",
      "helpUrl": ""
    },
    {
      "type": "codekid_turn",
      "message0": "Turn %1",
      "args0": [
        {
          "type": "field_dropdown",
          "name": "DIRECTION",
          "options": [
            [ "Left", "LEFT" ],
            [ "Right", "RIGHT" ]
          ]
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 230,
      "tooltip": "Turns the character 90 degrees.",
      "helpUrl": ""
    },
    {
      "type": "codekid_repeat",
      "message0": "Repeat %1 times %2 %3",
      "args0": [
        {
          "type": "field_number",
          "name": "TIMES",
          "value": 3,
          "min": 1,
          "max": 100
        },
        {
          "type": "input_dummy"
        },
        {
          "type": "input_statement",
          "name": "DO"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 120,
      "tooltip": "Repeats the inner blocks.",
      "helpUrl": ""
    },
    {
      "type": "codekid_if",
      "message0": "If path is clear %1 %2",
      "args0": [
        {
          "type": "input_dummy"
        },
        {
          "type": "input_statement",
          "name": "DO"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 210,
      "tooltip": "Executes the blocks inside only if the path ahead is clear.",
      "helpUrl": ""
    },
    {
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
    },
    {
      "type": "codekid_draw_move",
      "message0": "Move %1 steps",
      "args0": [
        {
          "type": "field_number",
          "name": "DISTANCE",
          "value": 100,
          "min": 1
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 230,
      "tooltip": "Moves the drawing cursor."
    },
    {
      "type": "codekid_draw_turn",
      "message0": "Turn %1 %2 degrees",
      "args0": [
        {
          "type": "field_dropdown",
          "name": "DIRECTION",
          "options": [
            [ "Left", "LEFT" ],
            [ "Right", "RIGHT" ]
          ]
        },
        {
          "type": "field_number",
          "name": "ANGLE",
          "value": 90,
          "min": 1,
          "max": 360
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 230,
      "tooltip": "Turns the drawing cursor by a specific angle."
    },
    {
      "type": "codekid_pen_down",
      "message0": "Pen Down",
      "previousStatement": null,
      "nextStatement": null,
      "colour": 160,
      "tooltip": "Start drawing lines."
    },
    {
      "type": "codekid_pen_up",
      "message0": "Pen Up",
      "previousStatement": null,
      "nextStatement": null,
      "colour": 160,
      "tooltip": "Stop drawing lines."
    },
    {
      "type": "codekid_say",
      "message0": "Say %1",
      "args0": [
        {
          "type": "field_input",
          "name": "MESSAGE",
          "text": "Hello!"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 290,
      "tooltip": "Makes the character say something."
    },
    {
      "type": "codekid_change_scene",
      "message0": "Change Scene to %1",
      "args0": [
        {
          "type": "field_dropdown",
          "name": "SCENE",
          "options": [
            [ "Forest", "forest" ],
            [ "Castle", "castle" ],
            [ "Home", "home" ]
          ]
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 290,
      "tooltip": "Changes the background scene."
    },
    {
      "type": "codekid_print",
      "message0": "Print %1",
      "args0": [
        {
          "type": "field_input",
          "name": "MESSAGE",
          "text": "Hello, World!"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 160,
      "tooltip": "Prints a message to the console."
    },
    {
      "type": "codekid_set_variable",
      "message0": "Set %1 to %2",
      "args0": [
        {
          "type": "field_input",
          "name": "VAR",
          "text": "score"
        },
        {
          "type": "field_number",
          "name": "VALUE",
          "value": 0
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 330,
      "tooltip": "Sets a variable to a value."
    },
    {
      "type": "codekid_increment",
      "message0": "Change %1 by 1",
      "args0": [
        {
          "type": "field_input",
          "name": "VAR",
          "text": "score"
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 330,
      "tooltip": "Increases a variable by 1."
    }
  ])
}
"""

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Rewritten blocks.ts")
