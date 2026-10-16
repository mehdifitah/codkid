<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;
use App\Models\Level;
use App\Models\Lesson;

class LessonSystemSeeder extends Seeder
{
    public function run(): void
    {
        DB::statement('SET FOREIGN_KEY_CHECKS=0;');
        Lesson::truncate();
        Level::truncate();
        DB::statement('SET FOREIGN_KEY_CHECKS=1;');

        $kidLevelsData = json_decode(<<<'JSON'
[
  {
    "name": "Level 1: What Is Coding?",
    "description": "Learn what a program is and how robots follow instructions.",
    "difficulty": "easy",
    "order": 1,
    "age_group": "kid"
  },
  {
    "name": "Level 2: Give Me Commands",
    "description": "Discover why the order of instructions matters.",
    "difficulty": "easy",
    "order": 2,
    "age_group": "kid"
  },
  {
    "name": "Level 3: Move & Turn",
    "description": "Control Robo's movement and directions on the grid.",
    "difficulty": "easy",
    "order": 3,
    "age_group": "kid"
  },
  {
    "name": "Level 4: Repeat It",
    "description": "Learn why repeating commands saves time and typing.",
    "difficulty": "easy",
    "order": 4,
    "age_group": "kid"
  },
  {
    "name": "Level 5: Loops",
    "description": "Master the Repeat loop block to run commands multiple times.",
    "difficulty": "medium",
    "order": 5,
    "age_group": "kid"
  },
  {
    "name": "Level 6: Make a Choice",
    "description": "Introduce IF conditions so Robo can make smart choices.",
    "difficulty": "medium",
    "order": 6,
    "age_group": "kid"
  },
  {
    "name": "Level 7: True or False",
    "description": "Understand Boolean decisions: yes or no, true or false.",
    "difficulty": "medium",
    "order": 7,
    "age_group": "kid"
  },
  {
    "name": "Level 8: Remember Things",
    "description": "Discover variables as friendly memory boxes for data.",
    "difficulty": "medium",
    "order": 8,
    "age_group": "kid"
  },
  {
    "name": "Level 9: Score & Counters",
    "description": "Change variable values to count stars and score points.",
    "difficulty": "medium",
    "order": 9,
    "age_group": "kid"
  },
  {
    "name": "Level 10: Find the Bug",
    "description": "Become a bug detective by finding and fixing mistakes in code.",
    "difficulty": "hard",
    "order": 10,
    "age_group": "kid"
  },
  {
    "name": "Level 11: Build an Algorithm",
    "description": "Combine steps into a complete problem-solving recipe.",
    "difficulty": "hard",
    "order": 11,
    "age_group": "kid"
  },
  {
    "name": "Level 12: Final Lesson",
    "description": "The grand graduation adventure combining everything you learned!",
    "difficulty": "hard",
    "order": 12,
    "age_group": "kid"
  }
]
JSON
        , true);

        $kidLessonsData = json_decode(<<<'JSON'
[
  {
    "level_idx": 0,
    "order": 1,
    "duration": 5,
    "age_group": "kid",
    "title": "What Is Coding?",
    "description": "Learn what a program is and how computers follow instructions.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "What is a Program?",
        "body": "A <strong>program</strong> is a list of instructions that tells the computer what to do.<br><br>Computers are super fast, but they cannot think for themselves. They need <em>you</em> to give them clear instructions!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Watch Robo Follow Instructions",
        "body": "See how two MOVE commands guide Robo straight to the flag!",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "Does a computer know what to do without instructions?",
        "options": [
          "Yes, computers guess on their own.",
          "No, they need instructions from us."
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Your Turn: Guide Robo!",
        "goal": "Add a MOVE block to help Robo reach the flag.",
        "allowedBlocks": [
          "codekid_move"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 1,
    "order": 1,
    "duration": 5,
    "age_group": "kid",
    "title": "Give Me Commands",
    "description": "Order matters when giving instructions.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Sequence Means Order",
        "body": "When we code, <strong>order matters</strong>!<br><br>Think about putting on your shoes and socks. If you put your shoes on first, you cannot put your socks on! Code works the exact same way."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Watch the Sequence",
        "body": "Robo moves forward, then turns right!",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          }
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": -1,
            "y": -1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If you want to walk through a closed door, what is the right order?",
        "options": [
          "Walk forward, then open the door.",
          "Open the door, then walk forward."
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Two Steps in Order",
        "goal": "Place two MOVE blocks in order to reach the flag.",
        "allowedBlocks": [
          "codekid_move"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 2,
    "order": 1,
    "duration": 8,
    "age_group": "kid",
    "title": "Move & Turn",
    "description": "Control Robo's direction with movement and turning.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Turning Corners",
        "body": "Robo can do more than walk straight! With <strong>TURN RIGHT</strong> and <strong>TURN LEFT</strong>, you can guide Robo around corners and through any maze."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Watch Robo Turn",
        "body": "Watch Robo move, turn right, and move down to the flag!",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If Robo is facing East (right) and turns right, which way is Robo facing?",
        "options": [
          "North (Up)",
          "South (Down)",
          "West (Left)"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Navigate the Corner",
        "goal": "Move, turn right, and move to reach the flag!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn"
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 1
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 3,
    "order": 1,
    "duration": 5,
    "age_group": "kid",
    "title": "Repeat It",
    "description": "Why repeat yourself when a loop can do it?",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Why Repeat?",
        "body": "Imagine writing: MOVE, MOVE, MOVE, MOVE... That is exhausting!<br><br>Smart programmers use a <strong>REPEAT</strong> block to tell the computer: 'Do this 4 times!'"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Watch the Repeat Block",
        "body": "See how a single REPEAT 3 block moves Robo 3 spaces!",
        "commands": [
          {
            "type": "REPEAT",
            "times": 3,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What is the best way to move forward 4 times?",
        "options": [
          "Drag 4 separate MOVE blocks.",
          "Use 1 REPEAT block set to 4."
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Use Repeat",
        "goal": "Use a REPEAT loop to reach the target flag in fewer blocks!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 4,
    "order": 1,
    "duration": 8,
    "age_group": "kid",
    "title": "Loops",
    "description": "Mastering loops for longer journeys.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Inside the Loop",
        "body": "Any command you put <em>inside</em> the loop block gets repeated.<br><br>Loops are one of the most powerful super-powers in programming!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "A 4-Step Loop",
        "body": "Watch Robo walk 4 steps using one loop!",
        "commands": [
          {
            "type": "REPEAT",
            "times": 4,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 5,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 4,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If a loop repeats 4 times, and has 1 MOVE inside, how many steps does Robo take?",
        "options": [
          "1 step",
          "4 steps",
          "5 steps"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Cross the Long Path",
        "goal": "Set the loop to repeat 4 times and reach the flag!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 5,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 4,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 5,
    "order": 1,
    "duration": 8,
    "age_group": "kid",
    "title": "Make a Choice",
    "description": "Help Robo make decisions using IF.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "What is an IF Condition?",
        "body": "Sometimes we only want to do something <strong>IF</strong> something else is true!<br><br>Example: <em>'IF it is raining, take an umbrella!'</em><br>If it is sunny, you don't need the umbrella."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Check Before Moving",
        "body": "Robo checks if the path is clear before taking a step!",
        "commands": [
          {
            "type": "IF_CLEAR",
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 0
          },
          "obstacles": [
            {
              "x": 2,
              "y": 0
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What does an IF block do?",
        "options": [
          "Makes a decision based on a condition.",
          "Repeats forever without stopping."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Use an IF Block",
        "goal": "Use 'If path is clear' to reach the flag safely without bumping into the obstacle.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_if"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 0
          },
          "obstacles": [
            {
              "x": 2,
              "y": 0
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 6,
    "order": 1,
    "duration": 5,
    "age_group": "kid",
    "title": "True or False",
    "description": "Understanding yes or no, true or false.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "True or False?",
        "body": "Computers test conditions to see if they are <strong>TRUE</strong> or <strong>FALSE</strong>.<br><br>Is the door open? TRUE or FALSE.<br>Is there a wall ahead? TRUE or FALSE."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Testing Conditions",
        "body": "Watch Robo test if the path is clear!",
        "commands": [
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If a brick wall is right in front of Robo, is the path clear?",
        "options": [
          "TRUE",
          "FALSE"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Step Safely",
        "goal": "Move Robo forward to the goal flag.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_if"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 7,
    "order": 1,
    "duration": 5,
    "age_group": "kid",
    "title": "Remember Things",
    "description": "Meet variables \u2014 memory boxes for your program.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Memory Boxes (Variables)",
        "body": "A <strong>variable</strong> is like a labeled box where your program saves information.<br><br>You can have a box named <code>score</code> or <code>coins</code> to remember numbers while your game plays!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Watch the Variable",
        "body": "See the variable 'score' start at 1, then change to 2, then 3!",
        "commands": [
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 1
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 2
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 3
          }
        ],
        "world": {
          "width": 1,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": -1,
            "y": -1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What is a variable used for in coding?",
        "options": [
          "To remember information in a named box.",
          "To turn off the computer."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Walk to the Goal",
        "goal": "Help Robo reach the flag to complete the memory lesson!",
        "allowedBlocks": [
          "codekid_move"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 8,
    "order": 1,
    "duration": 8,
    "age_group": "kid",
    "title": "Score & Counters",
    "description": "Changing variable values during the game.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Updating Variables",
        "body": "We can change the value inside our memory box!<br><br>Every time Robo grabs a star, we do:<br><code>score = score + 1</code><br>That increases the score by 1!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Counting Points",
        "body": "Watch the score variable go from 10 to 20!",
        "commands": [
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 10
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 20
          }
        ],
        "world": {
          "width": 1,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": -1,
            "y": -1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If your score is 2, and you add 1 more point, what is the new score?",
        "options": [
          "1",
          "3",
          "4"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Collect the Score",
        "goal": "Use a repeat loop to guide Robo 3 steps to the score flag!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 9,
    "order": 1,
    "duration": 10,
    "age_group": "kid",
    "title": "Find the Bug",
    "description": "Be a code detective and fix broken instructions.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "What is a Bug?",
        "body": "A <strong>bug</strong> is a mistake in a computer program that makes it do the wrong thing.<br><br><strong>Debugging</strong> means finding the mistake and fixing it! Every great programmer is a skilled bug detective."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Watch the Fix",
        "body": "See how fixing the turn direction lets Robo reach the flag!",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What is debugging?",
        "options": [
          "Catching real bugs in the garden.",
          "Finding and fixing mistakes in code."
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Fix the Wrong Turn!",
        "goal": "The code turns the wrong way (LEFT instead of RIGHT). Fix it to reach the flag!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn"
        ],
        "initialBlocks": "<xml><block type=\"codekid_move\"><next><block type=\"codekid_turn\"><field name=\"DIRECTION\">LEFT</field><next><block type=\"codekid_move\"></block></next></block></next></block></xml>",
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 1
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 10,
    "order": 1,
    "duration": 8,
    "age_group": "kid",
    "title": "Build an Algorithm",
    "description": "Thinking in step-by-step recipes to solve big problems.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "What is an Algorithm?",
        "body": "An <strong>algorithm</strong> is a step-by-step recipe to solve a puzzle.<br><br>Before you drag blocks, look at the maze and think: What steps do I need? Break it into small pieces!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "A 2-Part Algorithm",
        "body": "Watch Robo move forward, turn right, and step forward to the goal!",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What should you do before writing code?",
        "options": [
          "Break the problem into clear steps.",
          "Guess randomly without looking."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Build Your Algorithm",
        "goal": "Plan your steps to reach the flag around the obstacle!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn"
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 1
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 11,
    "order": 1,
    "duration": 15,
    "age_group": "kid",
    "title": "Final Lesson",
    "description": "The grand graduation puzzle combining loops, turns, and sequencing!",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Kids Graduation Challenge!",
        "body": "You have learned all the core foundations of computer science:<br><br>\u2714\ufe0f Commands & Sequence<br>\u2714\ufe0f Moving & Turning<br>\u2714\ufe0f Repeat Loops<br>\u2714\ufe0f IF Conditions<br>\u2714\ufe0f Variables<br>\u2714\ufe0f Debugging<br><br>Now put it all together for the final mission!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "The Grand Solution",
        "body": "Watch Robo navigate the graduation maze!",
        "commands": [
          {
            "type": "REPEAT",
            "times": 3,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "REPEAT",
            "times": 3,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 4,
          "height": 4,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 3
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            },
            {
              "x": 2,
              "y": 1
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "Which tool lets us repeat an action multiple times cleanly?",
        "options": [
          "A Loop",
          "A Bug",
          "A Keyboard"
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Final Maze Challenge",
        "goal": "Use loops and turns to guide Robo to the graduation flag!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn",
          "codekid_repeat"
        ],
        "world": {
          "width": 4,
          "height": 4,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 3
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            },
            {
              "x": 2,
              "y": 1
            },
            {
              "x": 3,
              "y": 2
            }
          ]
        }
      }
    ]
  }
]
JSON
        , true);

        $teenLevelsData = json_decode(<<<'JSON'
[
  {
    "name": "Level 1: How Programs Work",
    "description": "Explore the IPO model: Input, Processing, and Output execution.",
    "difficulty": "easy",
    "order": 1,
    "age_group": "teen"
  },
  {
    "name": "Level 2: Algorithms & Sequences",
    "description": "Formal algorithm specification, deterministic execution, and step efficiency.",
    "difficulty": "easy",
    "order": 2,
    "age_group": "teen"
  },
  {
    "name": "Level 3: Variables",
    "description": "Memory allocation, data types (int, float, bool, string), and initialization.",
    "difficulty": "easy",
    "order": 3,
    "age_group": "teen"
  },
  {
    "name": "Level 4: Changing Variables",
    "description": "State mutation, arithmetic operations, and shorthand assignment operators.",
    "difficulty": "easy",
    "order": 4,
    "age_group": "teen"
  },
  {
    "name": "Level 5: Data & Comparisons",
    "description": "Relational operators (==, !=, <, >, <=, >=) and boolean expressions.",
    "difficulty": "medium",
    "order": 5,
    "age_group": "teen"
  },
  {
    "name": "Level 6: Conditions",
    "description": "Control flow branching using the if (condition) statement.",
    "difficulty": "medium",
    "order": 6,
    "age_group": "teen"
  },
  {
    "name": "Level 7: Making Decisions",
    "description": "Two-way mutual exclusion and fallback paths with if/else statements.",
    "difficulty": "medium",
    "order": 7,
    "age_group": "teen"
  },
  {
    "name": "Level 8: Loops",
    "description": "Iteration mechanics: bounded loops, counter variables, and loop conditions.",
    "difficulty": "medium",
    "order": 8,
    "age_group": "teen"
  },
  {
    "name": "Level 9: Loops + Variables",
    "description": "The Accumulator Pattern: maintaining state and running totals across iterations.",
    "difficulty": "medium",
    "order": 9,
    "age_group": "teen"
  },
  {
    "name": "Level 10: Nested Logic",
    "description": "Composite structures: conditional evaluation inside loop bodies.",
    "difficulty": "hard",
    "order": 10,
    "age_group": "teen"
  },
  {
    "name": "Level 11: Functions",
    "description": "Procedural abstraction: subroutines, reusability, and the DRY principle.",
    "difficulty": "hard",
    "order": 11,
    "age_group": "teen"
  },
  {
    "name": "Level 12: Debugging",
    "description": "Diagnosing logic errors, off-by-one bugs, and tracing state changes.",
    "difficulty": "hard",
    "order": 12,
    "age_group": "teen"
  },
  {
    "name": "Level 13: Algorithms",
    "description": "Algorithm efficiency, Big-O concepts, and finding optimal solutions.",
    "difficulty": "hard",
    "order": 13,
    "age_group": "teen"
  },
  {
    "name": "Level 14: From Blocks to Code",
    "description": "Connecting visual Abstract Syntax Trees to typed C++ and JavaScript code.",
    "difficulty": "hard",
    "order": 14,
    "age_group": "teen"
  },
  {
    "name": "Level 15: Code Lab",
    "description": "Synthesizing multi-variable logic and loops in an open-ended programming sandbox.",
    "difficulty": "hard",
    "order": 15,
    "age_group": "teen"
  },
  {
    "name": "Level 16: Final Programming Lesson",
    "description": "Capstone engineering challenge testing full computational thinking.",
    "difficulty": "hard",
    "order": 16,
    "age_group": "teen"
  }
]
JSON
        , true);

        $teenLessonsData = json_decode(<<<'JSON'
[
  {
    "level_idx": 0,
    "order": 1,
    "duration": 6,
    "age_group": "teen",
    "title": "How Programs Work",
    "description": "Understand the Input -> Processing -> Output computational pipeline.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "The Von Neumann Architecture & IPO",
        "body": "Every software system operates on the <strong>IPO Model</strong>:<br><br>1. <strong>Input:</strong> Sensors, mouse clicks, keyboard events.<br>2. <strong>Processing:</strong> The CPU evaluates instructions sequentially in memory.<br>3. <strong>Output:</strong> Pixels rendered to screen, audio, or persistent state.<br><br>Code is the exact mathematical blueprint that directs the processing stage."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Execution Pipeline in Action",
        "body": "Watch the instruction pointer execute commands sequentially to update world state.",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          }
        ],
        "world": {
          "width": 4,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "In a video game engine, which component represents the 'Processing' stage?",
        "options": [
          "Reading joystick input (Input)",
          "Calculating player physics and collisions (Processing)",
          "Displaying frames on the monitor (Output)"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Execute the Pipeline",
        "goal": "Program a sequential coordinate transition to reach the target flag.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn"
        ],
        "world": {
          "width": 4,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 1
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 1,
    "order": 1,
    "duration": 8,
    "age_group": "teen",
    "title": "Algorithms & Sequences",
    "description": "Formal algorithm specification, deterministic flow, and step efficiency.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "What Defines an Algorithm?",
        "body": "An <strong>algorithm</strong> is an unambiguous, step-by-step procedure designed to solve a computational problem.<br><br>Key properties of algorithms:<br>\u2022 <strong>Determinism:</strong> Given the same input, it always produces the same output.<br>\u2022 <strong>Finiteness:</strong> It must terminate after a finite number of steps.<br>\u2022 <strong>Correctness:</strong> It guarantees meeting the goal specification."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Obstacle Avoidance Sequence",
        "body": "Observe an algorithm circumventing barrier blocks efficiently.",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_LEFT"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 4,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 1
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If an algorithm runs indefinitely without ever stopping, which requirement does it violate?",
        "options": [
          "Determinism",
          "Finiteness (Termination)",
          "Efficiency"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Pathfinding Sequence",
        "goal": "Construct an algorithm to circumvent the obstacle barrier and reach the goal.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn"
        ],
        "world": {
          "width": 4,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 1
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 2,
    "order": 1,
    "duration": 6,
    "age_group": "teen",
    "title": "Variables",
    "description": "Memory allocation, identifiers, and typed values (int, float, bool, string).",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Variables and Memory Addresses",
        "body": "A <strong>variable</strong> is a symbolic name bound to a specific location in computer memory (RAM).<br><br>In typed languages like C++:<br><code>int score = 0;</code> allocates 4 bytes for an integer.<br><code>bool isAlive = true;</code> allocates 1 byte for a boolean flag.<br><br>The identifier allows you to read and write that memory location anytime."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Memory State Tracking",
        "body": "Watch the variable inspector display memory updates in real time.",
        "commands": [
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 100
          },
          {
            "type": "SET_VARIABLE",
            "variable": "lives",
            "value": 3
          }
        ],
        "world": {
          "width": 1,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": -1,
            "y": -1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "Which data type is best suited for storing whether a player has collected the secret key?",
        "options": [
          "int (Integer)",
          "bool (Boolean: true/false)",
          "string (Text)"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Target Traversal",
        "goal": "Navigate to the designated coordinates to register target completion.",
        "allowedBlocks": [
          "codekid_move"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 3,
    "order": 1,
    "duration": 8,
    "age_group": "teen",
    "title": "Changing Variables",
    "description": "Mutation, arithmetic expressions, and assignment operators.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "State Mutation & Assignment Operators",
        "body": "In programming, <code>=</code> is the <strong>assignment operator</strong>, not mathematical equality.<br><br><code>score = score + 10;</code><br>Evaluates the right-hand side first, then writes the result back into memory.<br><br>In C++ and JavaScript, we use shorthand operators:<br>\u2022 <code>score += 10;</code> (Add and assign)<br>\u2022 <code>score++;</code> (Increment by 1)<br>\u2022 <code>lives--;</code> (Decrement by 1)"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Watch Arithmetic Mutation",
        "body": "Watch variable 'score' mutate: 10 -> 25 -> 50.",
        "commands": [
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 10
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 25
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 50
          }
        ],
        "world": {
          "width": 1,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": -1,
            "y": -1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If 'int x = 4; x *= 2; x++;', what is the final value of x?",
        "options": [
          "8",
          "9",
          "10"
        ],
        "correct": 1
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Multi-Step Traversal",
        "goal": "Use repeated steps to traverse the distance to the goal flag.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 4,
    "order": 1,
    "duration": 7,
    "age_group": "teen",
    "title": "Data & Comparisons",
    "description": "Relational operators and evaluating boolean expressions.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Relational Operators",
        "body": "Computers make decisions by evaluating <strong>expressions</strong> using relational operators:<br><br>\u2022 <code>==</code> Equal to (note: two equals signs!)<br>\u2022 <code>!=</code> Not equal to<br>\u2022 <code>&gt;</code> Greater than<br>\u2022 <code>&lt;</code> Less than<br>\u2022 <code>&gt;=</code> Greater than or equal to<br><br>Every comparison strictly evaluates to either <code>true</code> or <code>false</code>."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Comparison Evaluation",
        "body": "Evaluating (energy > 0) to authorize movement.",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "In C++ and JavaScript, what is the crucial difference between 'x = 5' and 'x == 5'?",
        "options": [
          "'==' performs comparison; '=' performs assignment.",
          "'=' performs comparison; '==' performs assignment.",
          "They are completely interchangeable."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Guarded Navigation",
        "goal": "Advance through the cleared lane to reach the target flag.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_if"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 5,
    "order": 1,
    "duration": 8,
    "age_group": "teen",
    "title": "Conditions",
    "description": "Control flow branching with the if statement.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Control Flow Branching",
        "body": "Normally code runs sequentially from top to bottom. The <strong>if statement</strong> introduces conditional branching:<br><br><code>if (pathIsClear()) {<br>&nbsp;&nbsp;move();<br>}</code><br><br>The inner block of code only runs if the predicate evaluates to <code>true</code>. If false, the CPU skips the entire block!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Conditional Guard in Action",
        "body": "See how Robo evaluates obstacle proximity before moving.",
        "commands": [
          {
            "type": "IF_CLEAR",
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 0
          },
          "obstacles": [
            {
              "x": 2,
              "y": 0
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "Given 'int health = 0;', will the block 'if (health > 0) { heal(); }' execute?",
        "options": [
          "No, because 0 > 0 evaluates to false.",
          "Yes, it always executes at least once."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Conditional Obstacle Guard",
        "goal": "Use an IF condition to advance only when safe from the obstacle wall.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_if"
        ],
        "world": {
          "width": 3,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 0
          },
          "obstacles": [
            {
              "x": 2,
              "y": 0
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 6,
    "order": 1,
    "duration": 8,
    "age_group": "teen",
    "title": "Making Decisions",
    "description": "Two-way branching and mutual exclusion with if/else.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Two-Way Branching (if / else)",
        "body": "When you have two mutually exclusive paths, use <strong>if ... else</strong>:<br><br><code>if (hasKey) {<br>&nbsp;&nbsp;openDoor();<br>} else {<br>&nbsp;&nbsp;searchRoom();<br>}</code><br><br>Guarantees that exactly one of the two blocks will execute, never both, and never neither!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Alternative Branch Execution",
        "body": "Watch Robo take alternative paths based on obstacle collision detection.",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 1
          },
          "obstacles": [
            {
              "x": 2,
              "y": 0
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "Can both the 'if' block and the 'else' block execute in the same evaluation pass?",
        "options": [
          "Never; they are mutually exclusive.",
          "Yes, if both conditions are met."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Binary Decision Path",
        "goal": "Navigate around the blocked cell by executing the alternative turn path.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn",
          "codekid_if"
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 1,
            "y": 1
          },
          "obstacles": [
            {
              "x": 2,
              "y": 0
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 7,
    "order": 1,
    "duration": 8,
    "age_group": "teen",
    "title": "Loops",
    "description": "Iteration mechanics: for and while loop structures.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Iteration & Bounded Loops",
        "body": "Loops automate repetitive computational tasks.<br><br>In C++ and JavaScript:<br><code>for (int i = 0; i &lt; 5; i++) {<br>&nbsp;&nbsp;move();<br>}</code><br><br>Three critical components:<br>1. <strong>Initialization:</strong> <code>int i = 0</code> (starting value)<br>2. <strong>Condition:</strong> <code>i &lt; 5</code> (termination test)<br>3. <strong>Update:</strong> <code>i++</code> (advancement step)"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Loop Iteration Counter",
        "body": "Watch the loop counter index progress from 0 through 4.",
        "commands": [
          {
            "type": "REPEAT",
            "times": 5,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 6,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 5,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "In 'for (int i = 0; i < 5; i++)', how many times does the body execute?",
        "options": [
          "5 times (for i = 0, 1, 2, 3, 4)",
          "4 times",
          "6 times"
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Bounded Iteration",
        "goal": "Use a repeat loop set to 5 to reach the target flag in minimal block statements.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 6,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 5,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 8,
    "order": 1,
    "duration": 9,
    "age_group": "teen",
    "title": "Loops + Variables",
    "description": "The Accumulator Pattern: maintaining state across iterations.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "The Accumulator Pattern",
        "body": "A classic algorithmic pattern combines loops with variable mutation:<br><br><code>int totalScore = 0;<br>for (int i = 0; i &lt; coins.length; i++) {<br>&nbsp;&nbsp;totalScore += coins[i].value;<br>}</code><br><br>Here, <code>totalScore</code> acts as an <strong>accumulator</strong>, retaining and updating state across every cycle of the loop."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "State Accumulation Trace",
        "body": "See the accumulator variable increment dynamically across loop iterations.",
        "commands": [
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 1
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 2
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 3
          },
          {
            "type": "SET_VARIABLE",
            "variable": "score",
            "value": 4
          }
        ],
        "world": {
          "width": 1,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": -1,
            "y": -1
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "If 'int total = 0;' and a loop runs 4 times adding 5 each time, what is 'total' at termination?",
        "options": [
          "20 (5 * 4)",
          "15",
          "25"
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Iterative Path Traversal",
        "goal": "Use a 4-cycle loop to traverse the grid lane to the target coordinates.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 5,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 4,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 9,
    "order": 1,
    "duration": 10,
    "age_group": "teen",
    "title": "Nested Logic",
    "description": "Composite structures: conditional evaluation inside loop bodies.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Nesting: Code Inside Code",
        "body": "Placing an <strong>if statement inside a loop</strong> creates adaptive control flow:<br><br><code>for (int i = 0; i &lt; 10; i++) {<br>&nbsp;&nbsp;if (pathIsClear()) {<br>&nbsp;&nbsp;&nbsp;&nbsp;move();<br>&nbsp;&nbsp;}<br>}</code><br><br>On every single iteration, the condition is re-evaluated with current environmental data."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Adaptive Scanner Loop",
        "body": "Watch Robo advance only when sensor evaluation passes inside the loop.",
        "commands": [
          {
            "type": "REPEAT",
            "times": 3,
            "body": [
              {
                "type": "IF_CLEAR",
                "body": [
                  {
                    "type": "MOVE"
                  }
                ]
              }
            ]
          }
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": [
            {
              "x": 3,
              "y": 0
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "Why is nesting an IF statement inside a loop considered adaptive programming?",
        "options": [
          "Because conditions can change on every iteration, dynamically steering behavior.",
          "Because it makes the CPU compile faster."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Construct Nested Logic",
        "goal": "Nest an IF condition inside a REPEAT loop to navigate safely to the flag without collision.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_if",
          "codekid_repeat"
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 0
          },
          "obstacles": [
            {
              "x": 3,
              "y": 0
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 10,
    "order": 1,
    "duration": 8,
    "age_group": "teen",
    "title": "Functions",
    "description": "Procedural abstraction: subroutines, reusability, and the DRY principle.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Functions and Procedural Abstraction",
        "body": "<strong>Don't Repeat Yourself (DRY)</strong> is a core software engineering principle.<br><br>A <strong>function</strong> encapsulates a series of statements into a reusable named callable unit:<br><br><code>void navigateCorner() {<br>&nbsp;&nbsp;move();<br>&nbsp;&nbsp;turnRight();<br>&nbsp;&nbsp;move();<br>}</code><br><br>Now calling <code>navigateCorner();</code> executes all 3 commands under one clean abstraction."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Reusable Routine Execution",
        "body": "Watch a repeated modular sequence navigate a stepped path.",
        "commands": [
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "MOVE"
          },
          {
            "type": "TURN_LEFT"
          },
          {
            "type": "MOVE"
          }
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 1
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What is the primary architectural benefit of decomposing code into functions?",
        "options": [
          "Code reusability, readability, and modular maintenance.",
          "Functions guarantee 0% memory usage."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Stepped Pathfinding",
        "goal": "Combine movement and turns in sequence to reach the destination flag.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn"
        ],
        "world": {
          "width": 3,
          "height": 3,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 2,
            "y": 1
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 11,
    "order": 1,
    "duration": 10,
    "age_group": "teen",
    "title": "Debugging",
    "description": "Diagnosing logic errors, off-by-one bugs, and tracing state changes.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Logic Errors & Off-By-One Bugs",
        "body": "Errors in code fall into three main categories:<br><br>1. <strong>Syntax Errors:</strong> Typos that violate language grammar (caught by compiler).<br>2. <strong>Runtime Errors:</strong> Crashes during execution (e.g., division by zero).<br>3. <strong>Logic Errors:</strong> Code runs fine, but produces the WRONG output!<br><br>The classic logic error is the <strong>Off-By-One Error (OBOE)</strong>, where a loop runs one iteration too many or too few."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Trace the Off-By-One Bug",
        "body": "Watch a loop stopping 1 unit short of the goal, and see the corrected 3-iteration run.",
        "commands": [
          {
            "type": "REPEAT",
            "times": 3,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What causes an Off-By-One logic error?",
        "options": [
          "An incorrect boundary comparison or loop limit (e.g. < instead of <=).",
          "The computer losing internet connectivity."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Debug the Loop Bound",
        "goal": "The loop is initialized to 2 iterations, stopping 1 unit short. Change it to 3 to fix the bug!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "initialBlocks": "<xml><block type=\"codekid_repeat\"><field name=\"TIMES\">2</field><statement name=\"DO\"><block type=\"codekid_move\"></block></statement></block></xml>",
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 12,
    "order": 1,
    "duration": 9,
    "age_group": "teen",
    "title": "Algorithms",
    "description": "Comparing solution efficiency, Big-O concepts, and optimization.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Algorithmic Complexity & Optimization",
        "body": "Two different algorithms can solve the same problem, but one can be far more efficient than the other.<br><br>We evaluate algorithms based on:<br>\u2022 <strong>Time Complexity:</strong> How execution time scales with input size.<br>\u2022 <strong>Space Complexity:</strong> How memory consumption scales.<br><br>Writing 10 separate blocks vs 1 loop block produces vastly superior code maintainability and efficiency."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Optimized Loop vs Raw Sequence",
        "body": "Compare 4 raw MOVE commands with 1 loop block.",
        "commands": [
          {
            "type": "REPEAT",
            "times": 4,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 5,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 4,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "Why is 'for (int i=0; i<100; i++) move();' preferred over 100 copy-pasted 'move();' lines?",
        "options": [
          "Far less code to maintain, smaller binary size, and zero code duplication.",
          "Because copy-pasted code runs faster."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Construct the Optimal Solution",
        "goal": "Use a loop structure to solve the 4-step path with maximum block efficiency.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 5,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 4,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 13,
    "order": 1,
    "duration": 12,
    "age_group": "teen",
    "title": "From Blocks to Code",
    "description": "Translating visual syntax trees to typed C++ and JavaScript code.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Abstract Syntax Trees (AST)",
        "body": "Visual programming blocks aren't a toy \u2014 they are a visual representation of an <strong>Abstract Syntax Tree (AST)</strong>!<br><br>A REPEAT block directly compiles to:<br><code>for (int i = 0; i &lt; times; i++) { ... }</code><br><br>An IF block directly compiles to:<br><code>if (condition) { ... }</code><br><br>In this lesson, inspect the generated textual code as you arrange your blocks."
      },
      {
        "type": "interactive",
        "interactiveType": "blocks_to_code",
        "badge": "SEE",
        "title": "Live Code Generation",
        "goal": "Snap blocks into place and watch actual C++ / JavaScript syntax generate in real time!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat",
          "codekid_turn"
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "In textual programming languages like C++ and Java, what characters enclose code blocks?",
        "options": [
          "Curly braces { }",
          "Square brackets [ ]",
          "Angle brackets < >"
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Generate & Execute Code",
        "goal": "Build an algorithm using a loop to reach the target, verifying the generated code output.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_repeat"
        ],
        "world": {
          "width": 4,
          "height": 1,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 0
          },
          "obstacles": []
        }
      }
    ]
  },
  {
    "level_idx": 14,
    "order": 1,
    "duration": 15,
    "age_group": "teen",
    "title": "Code Lab",
    "description": "Synthesizing multi-variable logic and loops in an open-ended programming sandbox.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Software Architecture in Code Lab",
        "body": "When solving complex software challenges, developers synthesize multiple concepts simultaneously:<br><br>\u2022 Sequential coordinate pathing<br>\u2022 Conditional obstacle avoidance<br>\u2022 Iterative loops for distance traversal<br><br>Plan your architecture before writing execution steps."
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Complex Arena Simulation",
        "body": "Observe an algorithm coordinating loops and turns through obstacles.",
        "commands": [
          {
            "type": "REPEAT",
            "times": 3,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "REPEAT",
            "times": 3,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 4,
          "height": 4,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 3
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            },
            {
              "x": 2,
              "y": 2
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "When debugging a multi-stage program with loops and turns, what is the best strategy?",
        "options": [
          "Test and verify each movement segment incrementally.",
          "Change everything at once without testing."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "Arena Navigation",
        "goal": "Navigate the arena around obstacle barriers to reach the target flag.",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn",
          "codekid_repeat",
          "codekid_if"
        ],
        "world": {
          "width": 4,
          "height": 4,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 3,
            "y": 3
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            },
            {
              "x": 2,
              "y": 2
            }
          ]
        }
      }
    ]
  },
  {
    "level_idx": 15,
    "order": 1,
    "duration": 20,
    "age_group": "teen",
    "title": "Final Programming Lesson",
    "description": "Capstone engineering challenge testing full computational thinking.",
    "content": [
      {
        "type": "text",
        "badge": "LEARN",
        "title": "Teen Capstone: The Master Labyrinth",
        "body": "You have mastered the foundations of computational engineering:<br><br>\u2714\ufe0f Computer architecture & the IPO model<br>\u2714\ufe0f Formal algorithms & deterministic sequences<br>\u2714\ufe0f Variables, data types, and state mutation<br>\u2714\ufe0f Relational comparisons & boolean logic<br>\u2714\ufe0f Control flow branching (if / else)<br>\u2714\ufe0f Bounded loops & the accumulator pattern<br>\u2714\ufe0f Nested logic & procedural abstraction<br>\u2714\ufe0f Debugging methodologies<br>\u2714\ufe0f Abstract Syntax Trees & code generation<br><br>Now solve the ultimate labyrinth challenge!"
      },
      {
        "type": "interactive",
        "interactiveType": "see",
        "badge": "SEE",
        "title": "Master Solution Preview",
        "body": "Preview the labyrinth navigation solution.",
        "commands": [
          {
            "type": "REPEAT",
            "times": 4,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          },
          {
            "type": "TURN_RIGHT"
          },
          {
            "type": "REPEAT",
            "times": 4,
            "body": [
              {
                "type": "MOVE"
              }
            ]
          }
        ],
        "world": {
          "width": 5,
          "height": 5,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 4,
            "y": 4
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            },
            {
              "x": 1,
              "y": 1
            },
            {
              "x": 2,
              "y": 3
            }
          ]
        }
      },
      {
        "type": "interactive",
        "interactiveType": "think",
        "badge": "THINK",
        "question": "What is the core essence of computational thinking in software engineering?",
        "options": [
          "Decomposing complex problems into algorithms, patterns, and logic.",
          "Typing code as quickly as possible."
        ],
        "correct": 0
      },
      {
        "type": "interactive",
        "interactiveType": "try",
        "badge": "TRY",
        "title": "The Master Labyrinth Challenge",
        "goal": "Engineer the complete navigation algorithm through the labyrinth to the graduation flag!",
        "allowedBlocks": [
          "codekid_move",
          "codekid_turn",
          "codekid_repeat",
          "codekid_if"
        ],
        "world": {
          "width": 5,
          "height": 5,
          "playerStart": {
            "x": 0,
            "y": 0
          },
          "playerStartDirection": "EAST",
          "target": {
            "x": 4,
            "y": 4
          },
          "obstacles": [
            {
              "x": 1,
              "y": 0
            },
            {
              "x": 1,
              "y": 1
            },
            {
              "x": 2,
              "y": 3
            },
            {
              "x": 3,
              "y": 4
            }
          ]
        }
      }
    ]
  }
]
JSON
        , true);

        $dbKidLevels = [];
        foreach ($kidLevelsData as $lvl) {
            $dbKidLevels[] = Level::create($lvl);
        }

        foreach ($kidLessonsData as $lsn) {
            $levelIdx = $lsn['level_idx'];
            unset($lsn['level_idx']);
            $lsn['level_id'] = $dbKidLevels[$levelIdx]->id;
            if (isset($lsn['duration'])) {
                $lsn['estimated_duration'] = $lsn['duration'];
                unset($lsn['duration']);
            }
            $lsn['content'] = json_encode($lsn['content']);
            Lesson::create($lsn);
        }

        $dbTeenLevels = [];
        foreach ($teenLevelsData as $lvl) {
            $dbTeenLevels[] = Level::create($lvl);
        }

        foreach ($teenLessonsData as $lsn) {
            $levelIdx = $lsn['level_idx'];
            unset($lsn['level_idx']);
            $lsn['level_id'] = $dbTeenLevels[$levelIdx]->id;
            if (isset($lsn['duration'])) {
                $lsn['estimated_duration'] = $lsn['duration'];
                unset($lsn['duration']);
            }
            $lsn['content'] = json_encode($lsn['content']);
            Lesson::create($lsn);
        }
    }
}
