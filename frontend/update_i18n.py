import re

path = 'src/i18n.ts'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

en_additions = """
    dashboard: 'Dashboard',
    code_lab: 'Code Lab',
    projects: 'Projects',
    certificate: 'Certificate',
    logout: 'Logout',
    hi_name: 'Hi, {name}!',
    ready_to_code: 'Ready to code your own games today?',
    next_mission_ready: 'Your next mission is ready:',
    achievements: 'Achievements',
    continue_mission: 'Continue Mission',
    explore_more: 'Explore More',
    xp: 'XP',
    badges: 'Badges',
    back: 'Back',
    reset: 'Reset',
    mission: 'Mission',
    objective: 'Objective',
    blocks: 'Blocks',
    text_code: 'Text Code',
    run: 'Run',
    step: 'Step',
    memory: 'Memory',
    no_variables: 'No variables',
    terminal: 'CodeKid Terminal',
    ready_execution: 'Ready for execution...',
    loop_runner_desc: 'Master the power of loops to automate repetitive tasks.',
    if_gate_desc: 'Make decisions in code using if/else statements.'
"""

ar_additions = """
    dashboard: 'Ù„ÙˆØ­Ø© Ø§Ù„Ù‚ÙŠØ§Ø¯Ø©',
    code_lab: 'Ù…Ø®ØªØ¨Ø± Ø§Ù„ÙƒÙˆØ¯',
    projects: 'Ø§Ù„Ù…Ø´Ø§Ø±ÙŠØ¹',
    certificate: 'Ø§Ù„Ø´Ù‡Ø§Ø¯Ø©',
    logout: 'ØªØ³Ø¬ÙŠÙ„ Ø®Ø±ÙˆØ¬',
    hi_name: 'Ù…Ø±Ø­Ø¨Ø§Ù‹ ÙŠØ§ {name}!',
    ready_to_code: 'Ù‡Ù„ Ø£Ù†Øª Ù…Ø³ØªØ¹Ø¯ Ù„Ø¨Ø±Ù…Ø¬Ø© Ø£Ù„Ø¹Ø§Ø¨Ùƒ Ø§Ù„ÙŠÙˆÙ…ØŸ',
    next_mission_ready: 'Ù…Ù‡Ù…ØªÙƒ Ø§Ù„ØªØ§Ù„ÙŠØ© Ø¬Ø§Ù‡Ø²Ø©:',
    achievements: 'Ø§Ù„Ø¥Ù†Ø¬Ø§Ø²Ø§Øª',
    continue_mission: 'Ù…ØªØ§Ø¨Ø¹Ø© Ø§Ù„Ù…Ù‡Ù…Ø©',
    explore_more: 'Ø§Ø³ØªÙƒØ´Ù  Ø§Ù„Ù…Ø²ÙŠØ¯',
    xp: 'Ù†Ù‚Ø§Ø· Ø§Ù„Ø®Ø¨Ø±Ø©',
    badges: 'Ø§Ù„Ø´Ø§Ø±Ø§Øª',
    back: 'Ø±Ø¬ÙˆØ¹',
    reset: 'Ø¥Ø¹Ø§Ø¯Ø© Ø¶Ø¨Ø·',
    mission: 'Ù…Ù‡Ù…Ø©',
    objective: 'Ø§Ù„Ù‡Ø¯Ù ',
    blocks: 'ÙƒØªÙ„',
    text_code: 'Ù†Øµ ÙƒÙˆØ¯',
    run: 'ØªØ´ØºÙŠÙ„',
    step: 'Ø®Ø·ÙˆØ©',
    memory: 'Ø§Ù„Ø°Ø§ÙƒØ±Ø©',
    no_variables: 'Ù„Ø§ ÙŠÙˆØ¬Ø¯ Ù…ØªØºÙŠØ±Ø§Øª',
    terminal: 'ÙˆØ­Ø¯Ø© ØªØ­ÙƒÙ… CodeKid',
    ready_execution: 'Ø¬Ø§Ù‡Ø² Ù„Ù„ØªÙ†Ù ÙŠØ°...',
    loop_runner_desc: 'Ø§Ø­ØªØ±Ù  Ù‚ÙˆØ© Ø§Ù„ØªÙƒØ±Ø§Ø± Ù„Ø£ØªÙ…ØªØ© Ø§Ù„Ù…Ù‡Ø§Ù… Ø§Ù„Ù…ØªÙƒØ±Ø±Ø.',
    if_gate_desc: 'Ø§ØªØ®Ø° Ù‚Ø±Ø§Ø±Ø§Øª Ù ÙŠ Ø§Ù„ÙƒÙˆØ¯ Ø¨Ø§Ø³ØªØ®Ø¯Ø§Ù… Ø´Ø±ÙˆØ· if/else.'
"""

text = re.sub(r"(en: \{.*?)(    // Home)", r"\1" + en_additions + r",\n\n\2", text, flags=re.DOTALL)
text = re.sub(r"(ar: \{.*?)(    // Home)", r"\1" + ar_additions + r",\n\n\2", text, flags=re.DOTALL)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
