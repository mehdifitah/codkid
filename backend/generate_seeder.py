import json

levels = [
    {"name": "Level 1: Programming Foundations", "description": "Understand what programs and instructions are.", "difficulty": "easy", "order": 1},
    {"name": "Level 2: Variables and Data", "description": "Learn how memory works, store values, and change them.", "difficulty": "easy", "order": 2},
    {"name": "Level 3: Decisions", "description": "Teach true, false, comparisons, and IF/ELSE logic.", "difficulty": "medium", "order": 3},
    {"name": "Level 4: Loops", "description": "Why do we need loops? Repeat, FOR, WHILE, and nested repetition.", "difficulty": "medium", "order": 4},
    {"name": "Level 5: Think Like a Programmer", "description": "Combine variables, loops, and conditions. Learn debugging.", "difficulty": "hard", "order": 5},
    {"name": "Level 6: Build", "description": "Project-based level. Apply previous concepts to build full programs.", "difficulty": "hard", "order": 6}
]

# Create Kids Lessons matching the prompt exactly
kids_lessons = []
# LEVEL 1
kids_lessons.extend([
    {"title": "What Is Programming?", "description": "Introduction to code.", "level_idx": 0, "order": 1, "duration": 5, "content": [
        {"type": "text", "title": "Programming", "body": "Programming is giving instructions to a computer."},
        {"type": "interactive", "interactiveType": "multiple_choice", "question": "What is a program?", "options": ["A set of instructions", "A picture", "A keyboard"], "correct": 0}
    ]},
    {"title": "Programs and Instructions", "description": "Learn what instructions do.", "level_idx": 0, "order": 2, "duration": 5, "content": [
        {"type": "text", "title": "Instructions", "body": "Computers need very specific instructions."},
        {"type": "interactive", "interactiveType": "instruction_ordering", "question": "Order the steps to eat an apple:", "options": ["Bite apple", "Pick up apple", "Swallow"], "correctOrder": [1, 0, 2]}
    ]},
    {"title": "Sequence \u2014 Order Matters", "description": "Why order is important.", "level_idx": 0, "order": 3, "duration": 8, "content": [
        {"type": "text", "title": "Sequence", "body": "Instructions must be in the correct order!"},
        {"type": "interactive", "interactiveType": "predict_output", "code": "MOVE\nTURN RIGHT\nMOVE", "question": "What happens if TURN RIGHT comes before the second MOVE?", "options": ["Character moves forward twice", "Character moves forward, turns right, then moves", "Character spins in place"], "correct": 1}
    ]},
    {"title": "Commands", "description": "Giving commands.", "level_idx": 0, "order": 4, "duration": 5, "content": [
        {"type": "text", "title": "Commands", "body": "Commands are the actions you tell the computer to do."}
    ]},
    {"title": "Movement and Direction", "description": "Moving around.", "level_idx": 0, "order": 5, "duration": 8, "content": [
        {"type": "text", "title": "Moving", "body": "Let\'s move the character to the target."},
        {"type": "interactive", "interactiveType": "movement_demo", "target": {"x": 2, "y": 0}, "initial": {"x": 0, "y": 0, "dir": "RIGHT"}, "allowed": ["MOVE"]}
    ]},
    {"title": "Your First Program", "description": "Put it all together.", "level_idx": 0, "order": 6, "duration": 10, "content": [
        {"type": "text", "title": "First Program", "body": "Write a program to solve this puzzle!"},
        {"type": "interactive", "interactiveType": "movement_demo", "target": {"x": 2, "y": -1}, "initial": {"x": 0, "y": 0, "dir": "RIGHT"}, "allowed": ["MOVE", "TURN_LEFT"]}
    ]}
])

# LEVEL 2
kids_lessons.extend([
    {"title": "What Is a Variable?", "description": "Memory boxes.", "level_idx": 1, "order": 1, "duration": 5, "content": [
        {"type": "text", "title": "Memory Box", "body": "A variable is like a box that remembers something, like your score!"},
        {"type": "interactive", "interactiveType": "variable_demo", "variable": "score", "initial": 0, "change": 0}
    ]},
    {"title": "Storing Values", "description": "Saving data.", "level_idx": 1, "order": 2, "duration": 6, "content": [
        {"type": "text", "title": "Storing", "body": "We can put a number into the box. score = 5"},
        {"type": "interactive", "interactiveType": "variable_demo", "variable": "score", "initial": 0, "change": 5}
    ]},
    {"title": "Changing Variables", "description": "Updating data.", "level_idx": 1, "order": 3, "duration": 8, "content": [
        {"type": "text", "title": "Changing", "body": "score = score + 1"},
        {"type": "interactive", "interactiveType": "variable_demo", "variable": "score", "initial": 5, "change": 1}
    ]},
    {"title": "Numbers and Simple Data", "description": "Working with numbers.", "level_idx": 1, "order": 4, "duration": 5, "content": [
        {"type": "text", "title": "Numbers", "body": "Variables can hold numbers."}
    ]},
    {"title": "Operators", "description": "Math in code.", "level_idx": 1, "order": 5, "duration": 8, "content": [
        {"type": "text", "title": "Math", "body": "We can add, subtract, multiply, and divide!"},
        {"type": "interactive", "interactiveType": "predict_output", "code": "x = 5\nx = x + 3", "question": "What is x?", "options": ["5", "3", "8"], "correct": 2}
    ]},
    {"title": "Increment and Decrement", "description": "++ and --", "level_idx": 1, "order": 6, "duration": 10, "content": [
        {"type": "text", "title": "Shortcuts", "body": "x++ means x = x + 1. x-- means x = x - 1."},
        {"type": "game_link", "game": "cube-counter", "title": "Practice in Cube Counter", "body": "Master variables by moving the cube to the target!"}
    ]}
])

# LEVEL 3
kids_lessons.extend([
    {"title": "True and False", "description": "Boolean values.", "level_idx": 2, "order": 1, "duration": 5, "content": [
        {"type": "text", "title": "Booleans", "body": "A condition can only be TRUE or FALSE."}
    ]},
    {"title": "Comparisons", "description": "Comparing values.", "level_idx": 2, "order": 2, "duration": 8, "content": [
        {"type": "text", "title": "Comparing", "body": "Is 5 > 3? Yes, TRUE!"},
        {"type": "interactive", "interactiveType": "multiple_choice", "question": "Is 10 < 5?", "options": ["TRUE", "FALSE"], "correct": 1}
    ]},
    {"title": "Introduction to IF", "description": "Making decisions.", "level_idx": 2, "order": 3, "duration": 8, "content": [
        {"type": "text", "title": "IF Statements", "body": "IF (score >= 10) then WIN!"},
        {"type": "interactive", "interactiveType": "predict_output", "code": "score = 10\nIF (score >= 10) WIN", "question": "Does WIN execute?", "options": ["Yes, TRUE", "No, FALSE"], "correct": 0}
    ]},
    {"title": "IF / ELSE", "description": "Alternative paths.", "level_idx": 2, "order": 4, "duration": 8, "content": [
        {"type": "text", "title": "ELSE", "body": "IF it rains, take umbrella. ELSE, take sunglasses!"}
    ]},
    {"title": "Combining Conditions", "description": "AND / OR.", "level_idx": 2, "order": 5, "duration": 10, "content": [
        {"type": "text", "title": "AND / OR", "body": "Use multiple conditions at once."},
        {"type": "game_link", "game": "if-gate", "title": "Practice in If Gate", "body": "Open the right gates using conditions!"}
    ]}
])

# LEVEL 4
kids_lessons.extend([
    {"title": "Why Do We Need Loops?", "description": "Avoiding repetition.", "level_idx": 3, "order": 1, "duration": 5, "content": [
        {"type": "text", "title": "Don't Repeat Yourself", "body": "Instead of writing MOVE 4 times, use a loop!"}
    ]},
    {"title": "Repeat", "description": "Basic loops.", "level_idx": 3, "order": 2, "duration": 8, "content": [
        {"type": "text", "title": "REPEAT block", "body": "REPEAT 4 { MOVE }"},
        {"type": "interactive", "interactiveType": "movement_demo", "target": {"x": 4, "y": 0}, "initial": {"x": 0, "y": 0, "dir": "RIGHT"}, "allowed": ["REPEAT", "MOVE"]}
    ]},
    {"title": "Loop Counters", "description": "Tracking iterations.", "level_idx": 3, "order": 3, "duration": 8, "content": [
        {"type": "text", "title": "Counting", "body": "Loops count how many times they run: Iteration 1, 2, 3..."}
    ]},
    {"title": "FOR Loops", "description": "Counting loops.", "level_idx": 3, "order": 4, "duration": 8, "content": [
        {"type": "text", "title": "FOR", "body": "A FOR loop is a special loop that counts."}
    ]},
    {"title": "WHILE Loops", "description": "Conditional loops.", "level_idx": 3, "order": 5, "duration": 8, "content": [
        {"type": "text", "title": "WHILE", "body": "WHILE (not at goal) { MOVE }"}
    ]},
    {"title": "Nested / Combined Repetition", "description": "Loops in loops.", "level_idx": 3, "order": 6, "duration": 10, "content": [
        {"type": "text", "title": "Loops in Loops", "body": "You can put a loop inside another loop!"},
        {"type": "game_link", "game": "loop-runner", "title": "Practice in Loop Runner", "body": "Use loops to run the track efficiently!"}
    ]}
])

# LEVEL 5
kids_lessons.extend([
    {"title": "Combining Variables + Conditions", "description": "Smart logic.", "level_idx": 4, "order": 1, "duration": 8, "content": [
        {"type": "text", "title": "Smart Logic", "body": "IF score == 10, level_up!"}
    ]},
    {"title": "Combining Loops + Conditions", "description": "Dynamic loops.", "level_idx": 4, "order": 2, "duration": 8, "content": [
        {"type": "text", "title": "Dynamic Loops", "body": "REPEAT 5 { IF (obstacle) { JUMP } ELSE { MOVE } }"}
    ]},
    {"title": "Debugging Programs", "description": "Finding bugs.", "level_idx": 4, "order": 3, "duration": 10, "content": [
        {"type": "text", "title": "Debugging", "body": "Sometimes code has mistakes (bugs). We have to fix them!"},
        {"type": "interactive", "interactiveType": "predict_output", "code": "REPEAT 3 { MOVE }", "question": "Target needs 4 moves. What is wrong?", "options": ["Should be REPEAT 4", "Should turn right", "Nothing is wrong"], "correct": 0}
    ]},
    {"title": "Breaking Problems Into Steps", "description": "Problem solving.", "level_idx": 4, "order": 4, "duration": 8, "content": [
        {"type": "text", "title": "Problem Solving", "body": "Break big problems into small steps."}
    ]},
    {"title": "Introduction to Functions", "description": "Reusable code.", "level_idx": 4, "order": 5, "duration": 10, "content": [
        {"type": "text", "title": "Functions", "body": "A function is a custom block of code you can use over and over."}
    ]}
])

# LEVEL 6
kids_lessons.extend([
    {"title": "Maze Solver", "description": "Project 1", "level_idx": 5, "order": 1, "duration": 15, "content": [
        {"type": "text", "title": "Project", "body": "Let's build a maze solver!"},
        {"type": "game_link", "game": "lab", "title": "Code Lab", "body": "Build your maze solver!"}
    ]},
    {"title": "Calculator", "description": "Project 2", "level_idx": 5, "order": 2, "duration": 15, "content": [
        {"type": "text", "title": "Project", "body": "Build a simple calculator using variables."}
    ]},
    {"title": "Mini Game", "description": "Final Project", "level_idx": 5, "order": 3, "duration": 20, "content": [
        {"type": "text", "title": "Final Project", "body": "Combine everything you learned!"},
        {"type": "game_link", "game": "lab", "title": "Code Lab", "body": "Build your ultimate project!"}
    ]}
])

# Teens gets a slightly modified copy for brevity in this script, but with syntax-based code blocks
teens_lessons = json.loads(json.dumps(kids_lessons))
# Add some teen-specific syntax flavor to a few items
for lesson in teens_lessons:
    for content in lesson['content']:
        if content['type'] == 'text':
            if 'score = score + 1' in content['body']:
                content['body'] += ' (In C++ or JS, we write: score++; )'
            if 'IF (score >= 10)' in content['body']:
                content['body'] += ' (Syntax: if (score >= 10) { win(); } )'
            if 'REPEAT 4 { MOVE }' in content['body']:
                content['body'] += ' (Syntax: for (int i=0; i<4; i++) { move(); } )'

php_code = f"""<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;
use App\Models\Level;
use App\Models\Lesson;

class LessonSystemSeeder extends Seeder
{{
    public function run(): void
    {{
        DB::statement('SET FOREIGN_KEY_CHECKS=0;');
        Lesson::truncate();
        Level::truncate();
        DB::statement('SET FOREIGN_KEY_CHECKS=1;');

        $levels = json_decode('{json.dumps(levels).replace("'", "\\'")}', true);
        $kids_lessons = json_decode('{json.dumps(kids_lessons).replace("'", "\\'")}', true);
        $teens_lessons = json_decode('{json.dumps(teens_lessons).replace("'", "\\'")}', true);

        foreach ($levels as $l) {{
            Level::create($l);
        }}
        $dbLevels = Level::orderBy('order')->get();

        foreach ($kids_lessons as $l) {{
            $l['level_id'] = $dbLevels[$l['level_idx']]->id;
            $l['age_group'] = 'kids';
            $l['content'] = json_encode($l['content']);
            unset($l['level_idx']);
            Lesson::create($l);
        }}

        foreach ($teens_lessons as $l) {{
            $l['level_id'] = $dbLevels[$l['level_idx']]->id;
            $l['age_group'] = 'teens';
            $l['content'] = json_encode($l['content']);
            unset($l['level_idx']);
            Lesson::create($l);
        }}
    }}
}}
"""

with open('database/seeders/LessonSystemSeeder.php', 'w', encoding='utf-8') as f:
    f.write(php_code)
