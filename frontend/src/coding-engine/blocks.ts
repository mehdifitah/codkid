import * as Blockly from 'blockly/core';


export const defineBlocks = () => {
  Blockly.defineBlocksWithJsonArray([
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
    },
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
