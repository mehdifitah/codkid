import * as Blockly from 'blockly/core'

export const defineBlocks = () => {
  Blockly.defineBlocksWithJsonArray([
    {
      "type": "codekid_move",
      "message0": "Move Forward",
      "previousStatement": null,
      "nextStatement": null,
      "colour": 230,
      "tooltip": "Moves the character one step forward.",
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
            ["Left ↺", "LEFT"],
            ["Right ↻", "RIGHT"]
          ]
        }
      ],
      "previousStatement": null,
      "nextStatement": null,
      "colour": 230,
      "tooltip": "Turns the character left or right.",
      "helpUrl": ""
    },
    {
      "type": "codekid_repeat",
      "message0": "Repeat %1 times %2 %3",
      "args0": [
        {
          "type": "field_number",
          "name": "TIMES",
          "value": 2,
          "min": 1,
          "max": 10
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
      "tooltip": "Repeats the blocks inside multiple times.",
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
    }
  ])
}
