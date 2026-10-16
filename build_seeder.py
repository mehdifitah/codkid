import json
import codecs

kids_levels = [
    {'order': 1, 'title': 'Level 1', 'description': 'What Is Coding?'},
    {'order': 2, 'title': 'Level 2', 'description': 'Give Me Commands!'},
    {'order': 3, 'title': 'Level 3', 'description': 'Move & Turn'},
    {'order': 4, 'title': 'Level 4', 'description': 'Repeat It!'},
    {'order': 5, 'title': 'Level 5', 'description': 'Loops'},
    {'order': 6, 'title': 'Level 6', 'description': 'Make a Choice'},
    {'order': 7, 'title': 'Level 7', 'description': 'True or False?'},
    {'order': 8, 'title': 'Level 8', 'description': 'Remember Things'},
    {'order': 9, 'title': 'Level 9', 'description': 'Score & Counters'},
    {'order': 10, 'title': 'Level 10', 'description': 'Find the Bug!'},
    {'order': 11, 'title': 'Level 11', 'description': 'Build an Algorithm'},
    {'order': 12, 'title': 'Level 12', 'description': 'Kids Final Lesson'}
]

kids_lessons = [
    # LEVEL 1
    {
        'title': 'What Is Coding?', 'description': 'Learn what a program is.', 'level_idx': 0, 'order': 1, 'duration': 5,
        'content': [
            {'type': 'text', 'title': 'What is a Program?', 'body': 'A program is a set of instructions that tells the computer what to do. Computers are very fast, but they need YOU to tell them exactly what to do!'},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'Does the computer know what to do without instructions?', 'options': ['Yes, computers are smart.', 'No, they need instructions from us.'], 'correct': 1}
        ]
    },
    # LEVEL 2
    {
        'title': 'Give Me Commands!', 'description': 'Order matters.', 'level_idx': 1, 'order': 1, 'duration': 5,
        'content': [
            {'type': 'text', 'title': 'Sequence', 'body': 'When we give instructions, the order matters! If we put instructions in the wrong order, the program won\'t work right.'},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'If you want to walk through a door, which order is correct?', 'options': ['Walk, then open door.', 'Open door, then walk.'], 'correct': 1}
        ]
    },
    # LEVEL 3
    {
        'title': 'Move & Turn', 'description': 'Control the character.', 'level_idx': 2, 'order': 1, 'duration': 8,
        'content': [
            {'type': 'text', 'title': 'Movement', 'body': 'We use commands like MOVE and TURN to control our robot.'},
            {'type': 'interactive', 'interactiveType': 'see', 'title': 'Watch Robo Move', 'body': 'See how two MOVE commands and a TURN command work!', 'commands': [{'type': 'MOVE'}, {'type': 'MOVE'}, {'type': 'TURN_RIGHT'}], 'world': {'width': 4, 'height': 4, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':-1, 'y':-1}, 'obstacles': []}},
            {'type': 'interactive', 'interactiveType': 'try', 'title': 'Your Turn!', 'goal': 'Make Robo reach the flag.', 'allowedBlocks': ['codekid_move'], 'world': {'width': 4, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':3, 'y':0}, 'obstacles': []}}
        ]
    },
    # LEVEL 4
    {
        'title': 'Repeat It!', 'description': 'Why do we need loops?', 'level_idx': 3, 'order': 1, 'duration': 5,
        'content': [
            {'type': 'text', 'title': 'Repetition', 'body': 'Look at this code:<br><br>MOVE<br>MOVE<br>MOVE<br>MOVE<br><br>Do we really need to write MOVE four times? That is a lot of typing!'},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'Is there a better way to do something 4 times?', 'options': ['Write it 4 times.', 'Use a block that repeats things.'], 'correct': 1}
        ]
    },
    # LEVEL 5
    {
        'title': 'Loops', 'description': 'Using the repeat block.', 'level_idx': 4, 'order': 1, 'duration': 8,
        'content': [
            {'type': 'text', 'title': 'The Loop', 'body': 'A LOOP repeats commands for us. We can put MOVE inside a REPEAT 4 block!'},
            {'type': 'interactive', 'interactiveType': 'see', 'title': 'Watch the Loop', 'body': 'See the loop execute 4 times!', 'commands': [{'type': 'REPEAT', 'times': 4, 'body': [{'type': 'MOVE'}]}], 'world': {'width': 5, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':4, 'y':0}, 'obstacles': []}},
            {'type': 'interactive', 'interactiveType': 'try', 'title': 'Use a Loop', 'goal': 'Make Robo move 4 times using a REPEAT loop.', 'allowedBlocks': ['codekid_move', 'codekid_repeat'], 'world': {'width': 5, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':4, 'y':0}, 'obstacles': []}}
        ]
    },
    # LEVEL 6
    {
        'title': 'Make a Choice', 'description': 'Introducing IF conditions.', 'level_idx': 5, 'order': 1, 'duration': 8,
        'content': [
            {'type': 'text', 'title': 'Conditions', 'body': 'Sometimes we only want to do something IF something else is true. "If it is raining, take an umbrella!"'},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'What does IF do?', 'options': ['Makes a choice.', 'Repeats forever.'], 'correct': 0},
            {'type': 'interactive', 'interactiveType': 'try', 'title': 'Use IF', 'goal': 'Use "If path is clear" to move without hitting the wall.', 'allowedBlocks': ['codekid_move', 'codekid_if'], 'world': {'width': 3, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':1, 'y':0}, 'obstacles': [{'x':2, 'y':0}]}}
        ]
    },
    # LEVEL 7
    {
        'title': 'True or False?', 'description': 'Simple Boolean thinking.', 'level_idx': 6, 'order': 1, 'duration': 5,
        'content': [
            {'type': 'text', 'title': 'True or False', 'body': 'A condition is always either TRUE or FALSE. Is there a star? Is the path clear?'},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'If a wall is directly in front of Robo, is the path clear?', 'options': ['TRUE', 'FALSE'], 'correct': 1}
        ]
    },
    # LEVEL 8
    {
        'title': 'Remember Things', 'description': 'Introducing variables.', 'level_idx': 7, 'order': 1, 'duration': 5,
        'content': [
            {'type': 'text', 'title': 'Memory Box', 'body': 'A variable is like a named box where the program remembers something, like your score! score = 0'},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'What is a variable?', 'options': ['A movement block.', 'A box that remembers something.'], 'correct': 1}
        ]
    },
    # LEVEL 9
    {
        'title': 'Score & Counters', 'description': 'Changing variables.', 'level_idx': 8, 'order': 1, 'duration': 8,
        'content': [
            {'type': 'text', 'title': 'Changing Values', 'body': 'We can change the value inside the box. score = score + 1 (or score++) increases the score!'},
            {'type': 'interactive', 'interactiveType': 'see', 'title': 'Watch the Score', 'body': 'See the score go up!', 'commands': [{'type': 'SET_VAR', 'var': 'score', 'value': 1}, {'type': 'SET_VAR', 'var': 'score', 'value': 2}, {'type': 'SET_VAR', 'var': 'score', 'value': 3}], 'world': {'width': 1, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':-1, 'y':-1}, 'obstacles': []}},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'If score is 2, and we do score++, what is the new score?', 'options': ['1', '3', '4'], 'correct': 1}
        ]
    },
    # LEVEL 10
    {
        'title': 'Find the Bug!', 'description': 'Debugging simple programs.', 'level_idx': 9, 'order': 1, 'duration': 10,
        'content': [
            {'type': 'text', 'title': 'Bugs', 'body': 'A bug is a mistake in a program. Debugging means finding and fixing the mistake!'},
            {'type': 'interactive', 'interactiveType': 'try', 'title': 'Fix the Bug!', 'goal': 'Robo needs to reach the flag, but the code turns the wrong way. Fix it!', 'allowedBlocks': ['codekid_move', 'codekid_turn'], 'initialBlocks': '<xml><block type="codekid_move"><next><block type="codekid_turn"><field name="DIRECTION">LEFT</field></block></next></block></xml>', 'world': {'width': 3, 'height': 2, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':1, 'y':1}, 'obstacles': []}}
        ]
    },
    # LEVEL 11
    {
        'title': 'Build an Algorithm', 'description': 'Thinking in steps.', 'level_idx': 10, 'order': 1, 'duration': 8,
        'content': [
            {'type': 'text', 'title': 'Algorithms', 'body': 'An algorithm is just a list of steps to solve a problem. Think before you code!'},
            {'type': 'interactive', 'interactiveType': 'think', 'question': 'What should you do before writing code?', 'options': ['Start randomly dragging blocks.', 'Break the problem into steps.'], 'correct': 1}
        ]
    },
    # LEVEL 12
    {
        'title': 'Kids Final Lesson', 'description': 'Combine what you learned.', 'level_idx': 11, 'order': 1, 'duration': 15,
        'content': [
            {'type': 'text', 'title': 'Final Challenge', 'body': 'Combine sequence, loops, and conditions to solve the final puzzle!'},
            {'type': 'interactive', 'interactiveType': 'try', 'title': 'Final Puzzle', 'goal': 'Use a loop and movement to reach the flag!', 'allowedBlocks': ['codekid_move', 'codekid_turn', 'codekid_repeat'], 'world': {'width': 4, 'height': 4, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':3, 'y':3}, 'obstacles': [{'x':1,'y':0}, {'x':2,'y':1}, {'x':3,'y':2}]}}
        ]
    }
]

teens_levels = [
    {'order': 1, 'title': 'Level 1', 'description': 'How Programs Work'},
    {'order': 2, 'title': 'Level 2', 'description': 'Algorithms & Sequences'},
    {'order': 3, 'title': 'Level 3', 'description': 'Variables'},
    {'order': 4, 'title': 'Level 4', 'description': 'Changing Variables'},
    {'order': 5, 'title': 'Level 5', 'description': 'Data & Comparisons'},
    {'order': 6, 'title': 'Level 6', 'description': 'Conditions'},
    {'order': 7, 'title': 'Level 7', 'description': 'Making Decisions'},
    {'order': 8, 'title': 'Level 8', 'description': 'Loops'},
    {'order': 9, 'title': 'Level 9', 'description': 'Loops + Variables'},
    {'order': 10, 'title': 'Level 10', 'description': 'Nested Logic'},
    {'order': 11, 'title': 'Level 11', 'description': 'Functions'},
    {'order': 12, 'title': 'Level 12', 'description': 'Debugging'},
    {'order': 13, 'title': 'Level 13', 'description': 'Algorithms'},
    {'order': 14, 'title': 'Level 14', 'description': 'From Blocks to Code'},
    {'order': 15, 'title': 'Level 15', 'description': 'Code Lab'},
    {'order': 16, 'title': 'Level 16', 'description': 'Final Programming Lesson'}
]

teens_lessons = [
    {'title': 'How Programs Work', 'description': 'Input -> Instructions -> Output', 'level_idx': 0, 'order': 1, 'duration': 5, 'content': [
        {'type': 'text', 'title': 'Program Execution', 'body': 'Programs take input, process it through instructions, and produce output.'},
        {'type': 'interactive', 'interactiveType': 'think', 'question': 'Which is an example of output?', 'options': ['Pressing a keyboard key.', 'A character moving on screen.'], 'correct': 1}
    ]},
    {'title': 'Algorithms & Sequences', 'description': 'Ordered logic.', 'level_idx': 1, 'order': 1, 'duration': 8, 'content': [
        {'type': 'text', 'title': 'Algorithms', 'body': 'An algorithm is a structured sequence of steps.'},
        {'type': 'interactive', 'interactiveType': 'try', 'title': 'Sequence', 'goal': 'Navigate around the block.', 'allowedBlocks': ['codekid_move', 'codekid_turn'], 'world': {'width': 3, 'height': 3, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':2, 'y':2}, 'obstacles': [{'x':1,'y':1}]}}
    ]},
    {'title': 'Variables', 'description': 'Storing values.', 'level_idx': 2, 'order': 1, 'duration': 5, 'content': [
        {'type': 'text', 'title': 'Storing Data', 'body': 'Variables store values like score = 0 and lives = 3 in memory.'},
        {'type': 'interactive', 'interactiveType': 'think', 'question': 'Why do we use variables?', 'options': ['To move the player.', 'To store and read values.'], 'correct': 1}
    ]},
    {'title': 'Changing Variables', 'description': 'Mutating data.', 'level_idx': 3, 'order': 1, 'duration': 8, 'content': [
        {'type': 'text', 'title': 'Mutation', 'body': 'Values change during execution. score++ increments it by 1.'},
        {'type': 'interactive', 'interactiveType': 'see', 'title': 'Watch the Score', 'body': 'score = score + 5', 'commands': [{'type': 'SET_VAR', 'var': 'score', 'value': 5}, {'type': 'SET_VAR', 'var': 'score', 'value': 10}], 'world': {'width': 1, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':-1, 'y':-1}, 'obstacles': []}}
    ]},
    {'title': 'Data & Comparisons', 'description': 'Basic values.', 'level_idx': 4, 'order': 1, 'duration': 5, 'content': [
        {'type': 'text', 'title': 'Comparisons', 'body': 'We use > < == != to compare data. Is score > 10?'},
        {'type': 'interactive', 'interactiveType': 'think', 'question': 'What does lives == 0 mean?', 'options': ['Assign lives to 0.', 'Check if lives is exactly 0.'], 'correct': 1}
    ]},
    {'title': 'Conditions', 'description': 'The IF statement.', 'level_idx': 5, 'order': 1, 'duration': 8, 'content': [
        {'type': 'text', 'title': 'IF', 'body': 'if (score > 10) { ... } runs code ONLY if the condition is true.'},
        {'type': 'interactive', 'interactiveType': 'try', 'title': 'Use IF', 'goal': 'Use IF to avoid the obstacle.', 'allowedBlocks': ['codekid_move', 'codekid_if'], 'world': {'width': 3, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':1, 'y':0}, 'obstacles': [{'x':2, 'y':0}]}}
    ]},
    {'title': 'Making Decisions', 'description': 'IF/ELSE paths.', 'level_idx': 6, 'order': 1, 'duration': 5, 'content': [
        {'type': 'text', 'title': 'IF/ELSE', 'body': 'IF condition is true, do A. ELSE, do B. This branches execution.'},
        {'type': 'interactive', 'interactiveType': 'think', 'question': 'If a condition is false in an IF/ELSE block, what happens?', 'options': ['The program crashes.', 'The ELSE block executes.'], 'correct': 1}
    ]},
    {'title': 'Loops', 'description': 'Repetition.', 'level_idx': 7, 'order': 1, 'duration': 8, 'content': [
        {'type': 'text', 'title': 'Repetition', 'body': 'Loops allow you to run the same code multiple times without rewriting it.'},
        {'type': 'interactive', 'interactiveType': 'try', 'title': 'For Loop', 'goal': 'Repeat movement 5 times.', 'allowedBlocks': ['codekid_move', 'codekid_repeat'], 'world': {'width': 6, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':5, 'y':0}, 'obstacles': []}}
    ]},
    {'title': 'Loops + Variables', 'description': 'Counters.', 'level_idx': 8, 'order': 1, 'duration': 8, 'content': [
        {'type': 'text', 'title': 'Counters', 'body': 'Combining loops and variables lets you count iterations!'},
        {'type': 'interactive', 'interactiveType': 'see', 'title': 'Counter Loop', 'body': 'repeat(5) { score++ }', 'commands': [{'type': 'SET_VAR', 'var': 'score', 'value': 1}, {'type': 'SET_VAR', 'var': 'score', 'value': 2}, {'type': 'SET_VAR', 'var': 'score', 'value': 3}, {'type': 'SET_VAR', 'var': 'score', 'value': 4}, {'type': 'SET_VAR', 'var': 'score', 'value': 5}], 'world': {'width': 1, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':-1, 'y':-1}, 'obstacles': []}}
    ]},
    {'title': 'Nested Logic', 'description': 'Code inside code.', 'level_idx': 9, 'order': 1, 'duration': 10, 'content': [
        {'type': 'text', 'title': 'Nesting', 'body': 'You can put an IF inside a REPEAT loop to constantly check conditions!'},
        {'type': 'interactive', 'interactiveType': 'try', 'title': 'Nested IF', 'goal': 'Put an IF inside a loop to reach the target safely.', 'allowedBlocks': ['codekid_move', 'codekid_if', 'codekid_repeat'], 'world': {'width': 4, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':2, 'y':0}, 'obstacles': [{'x':3, 'y':0}]}}
    ]},
    {'title': 'Functions', 'description': 'Reusable code.', 'level_idx': 10, 'order': 1, 'duration': 5, 'content': [
        {'type': 'text', 'title': 'Functions', 'body': 'A function groups instructions under a name so you can reuse it easily.'},
        {'type': 'interactive', 'interactiveType': 'think', 'question': 'Why do functions reduce repeated logic?', 'options': ['Because they write themselves.', 'Because you can call the function name instead of rewriting the code.'], 'correct': 1}
    ]},
    {'title': 'Debugging', 'description': 'Fix logic errors.', 'level_idx': 11, 'order': 1, 'duration': 10, 'content': [
        {'type': 'text', 'title': 'Logic Errors', 'body': 'Sometimes code runs, but does the WRONG thing. This is a logic error.'},
        {'type': 'interactive', 'interactiveType': 'try', 'title': 'Fix It', 'goal': 'The loop is set to 2, but target is 3 spaces away. Fix it!', 'allowedBlocks': ['codekid_move', 'codekid_repeat'], 'initialBlocks': '<xml><block type="codekid_repeat"><field name="TIMES">2</field><statement name="DO"><block type="codekid_move"></block></statement></block></xml>', 'world': {'width': 4, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':3, 'y':0}, 'obstacles': []}}
    ]},
    {'title': 'Algorithms', 'description': 'Compare solutions.', 'level_idx': 12, 'order': 1, 'duration': 5, 'content': [
        {'type': 'text', 'title': 'Efficiency', 'body': 'Solution A uses 4 MOVE blocks. Solution B uses 1 REPEAT block and 1 MOVE block. Both work, but B is more efficient!'},
        {'type': 'interactive', 'interactiveType': 'think', 'question': 'Which is clearer to read?', 'options': ['100 MOVE blocks.', 'REPEAT 100 { MOVE }'], 'correct': 1}
    ]},
    {'title': 'From Blocks to Code', 'description': 'Blockly is real code.', 'level_idx': 13, 'order': 1, 'duration': 10, 'content': [
        {'type': 'text', 'title': 'Real Code', 'body': 'Blockly blocks represent actual programming syntax! A REPEAT block translates to a for-loop.'},
        {'type': 'interactive', 'interactiveType': 'blocks_to_code', 'title': 'See the Code', 'goal': 'Place a REPEAT block and watch the textual code generate instantly!', 'allowedBlocks': ['codekid_move', 'codekid_repeat'], 'world': {'width': 4, 'height': 1, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':3, 'y':0}, 'obstacles': []}}
    ]},
    {'title': 'Code Lab', 'description': 'Mini terminal.', 'level_idx': 14, 'order': 1, 'duration': 10, 'content': [
        {'type': 'text', 'title': 'Mini IDE', 'body': 'Welcome to Code Lab. Try combining everything you have learned!'},
        {'type': 'interactive', 'interactiveType': 'try', 'title': 'Sandbox', 'goal': 'Reach the flag using any blocks.', 'allowedBlocks': ['codekid_move', 'codekid_turn', 'codekid_repeat', 'codekid_if'], 'world': {'width': 5, 'height': 5, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':4, 'y':4}, 'obstacles': [{'x':1,'y':0}, {'x':2,'y':2}]}}
    ]},
    {'title': 'Final Programming Lesson', 'description': 'The ultimate challenge.', 'level_idx': 15, 'order': 1, 'duration': 20, 'content': [
        {'type': 'text', 'title': 'The Final Challenge', 'body': 'You have learned sequence, loops, conditions, and debugging. Now combine them!'},
        {'type': 'interactive', 'interactiveType': 'try', 'title': 'Final Boss', 'goal': 'Navigate the maze to the finish!', 'allowedBlocks': ['codekid_move', 'codekid_turn', 'codekid_repeat', 'codekid_if'], 'world': {'width': 6, 'height': 6, 'playerStart': {'x':0, 'y':0}, 'playerStartDirection': 'EAST', 'target': {'x':5, 'y':5}, 'obstacles': [{'x':1,'y':0}, {'x':1,'y':1}, {'x':1,'y':2}, {'x':3,'y':5}, {'x':3,'y':4}, {'x':3,'y':3}]}}
    ]}
]

php_content = """<?php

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

        $kids_levels = """ + json.dumps(kids_levels) + """;
        $kids_lessons = """ + json.dumps(kids_lessons) + """;

        $teens_levels = """ + json.dumps(teens_levels) + """;
        $teens_lessons = """ + json.dumps(teens_lessons) + """;

        $kids_db_levels = [];
        foreach ($kids_levels as $l) {
            $l['age_group'] = 'kids';
            $kids_db_levels[] = Level::create($l);
        }

        foreach ($kids_lessons as $l) {
            $l['level_id'] = $kids_db_levels[$l['level_idx']]->id;
            $l['age_group'] = 'kids';
            $l['content'] = json_encode($l['content']);
            unset($l['level_idx']);
            Lesson::create($l);
        }

        $teens_db_levels = [];
        foreach ($teens_levels as $l) {
            $l['age_group'] = 'teen';
            $teens_db_levels[] = Level::create($l);
        }

        foreach ($teens_lessons as $l) {
            $l['level_id'] = $teens_db_levels[$l['level_idx']]->id;
            $l['age_group'] = 'teen';
            $l['content'] = json_encode($l['content']);
            unset($l['level_idx']);
            Lesson::create($l);
        }
    }
}
"""

with codecs.open('backend/database/seeders/LessonSystemSeeder.php', 'w', 'utf-8') as f:
    f.write(php_content)

print("Generated LessonSystemSeeder.php!")
