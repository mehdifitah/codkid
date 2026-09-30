import os
import re
import json

def read_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def write_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

# 1. Update DashboardView.vue
dash = read_file('src/views/DashboardView.vue')
dash = dash.replace('Hi, {{ firstName }}!', '{{ $t("hi_name", { name: firstName }) }}')
dash = dash.replace('Ready to code your own games today?', '{{ $t("ready_to_code") }}')
dash = dash.replace('Your next mission is ready:', '{{ $t("next_mission_ready") }}')
dash = dash.replace('Achievements', '{{ $t("achievements") }}')
dash = dash.replace('Continue Mission', '{{ $t("continue_mission") }}')
dash = dash.replace('Explore More', '{{ $t("explore_more") }}')
dash = dash.replace('XP', '{{ $t("xp") }}')
dash = dash.replace('Badges', '{{ $t("badges") }}')
write_file('src/views/DashboardView.vue', dash)

# 2. Update StudentLayout.vue
layout = read_file('src/layouts/StudentLayout.vue')
layout = layout.replace('Dashboard', '{{ t("dashboard") }}')
layout = layout.replace('Code Lab', '{{ t("code_lab") }}')
layout = layout.replace('Projects', '{{ t("projects") }}')
layout = layout.replace('Certificate', '{{ t("certificate") }}')
layout = layout.replace('Logout', '{{ t("logout") }}')
write_file('src/layouts/StudentLayout.vue', layout)

# 3. Update CodeLabView.vue
lab = read_file('src/views/CodeLabView.vue')
lab = lab.replace('>Back<', '>{{ $t("back") }}<')
lab = lab.replace('Code Lab', '{{ $t("code_lab") }}')
lab = lab.replace('>Reset<', '>{{ $t("reset") }}<')
lab = lab.replace(">{{ theme === 'kids' ? 'Mission' : 'Objective' }}<", ">{{ theme === 'kids' ? $t('mission') : $t('objective') }}<")
lab = lab.replace('>Blocks<', '>{{ $t("blocks") }}<')
lab = lab.replace('>Text Code<', '>{{ $t("text_code") }}<')
lab = lab.replace('>Run<', '>{{ $t("run") }}<')
lab = lab.replace('>Step<', '>{{ $t("step") }}<')
lab = lab.replace('>Memory<', '>{{ $t("memory") }}<')
lab = lab.replace('No variables', '{{ $t("no_variables") }}')
lab = lab.replace('CodeKid Terminal', '{{ $t("terminal") }}')
lab = lab.replace('Ready for execution...', '{{ $t("ready_execution") }}')
write_file('src/views/CodeLabView.vue', lab)

# 4. Update CodeGamesView.vue and others if needed
games = read_file('src/views/CodeGamesView.vue')
games = games.replace('Learn the basics of variables by adding or subtracting.', '{{ $t("cube_counter_desc") }}')
games = games.replace('Master the power of loops to automate repetitive tasks.', '{{ $t("loop_runner_desc") }}')
games = games.replace('Make decisions in code using if/else statements.', '{{ $t("if_gate_desc") }}')
write_file('src/views/CodeGamesView.vue', games)
