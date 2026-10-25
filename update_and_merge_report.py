import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn
import os
import sys

CH12_PATH = r"C:\Users\user\Downloads\editrerpot\CodeKid_Chapters_1_2_Professor_Corrected.docx"
CH3_DRAFT_PATH = r"C:\Users\user\Downloads\editrerpot\CodeKid_Chapter_3_Methodology_Draft.docx"
CH3_UPDATED_PATH = r"C:\codkid\CodeKid_Chapter_3_Updated.docx"
FINAL_DOCX_PATH = r"C:\codkid\CodeKid_Chapters_1_to_3_Final_Report.docx"

print("Loading Chapter 3 draft:", CH3_DRAFT_PATH)
doc3 = docx.Document(CH3_DRAFT_PATH)

def set_cell_background(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

# -------------------------------------------------------------
# 1. Update Section 3.7.5: Learning Path and Progression Design
# -------------------------------------------------------------
print("Updating Section 3.7.5...")
for i, p in enumerate(doc3.paragraphs):
    if "3.7.5 Learning Path and Progression Design" in p.text:
        # Paragraphs following this heading
        p1 = doc3.paragraphs[i+1]
        p2 = doc3.paragraphs[i+2]
        p1.text = (
            "Each authenticated Student belongs to a CodeKid learner group and receives its corresponding curriculum. "
            "The Kid path consists of 12 introductory levels (ages 7–10) focusing on sequencing, loops, and visual block manipulation, "
            "while the Teen path consists of 16 advanced levels (ages 11–14) introducing conditional branching, nested structures, "
            "variables, and typed C++ syntax. Curriculum progression is strictly account-specific: completion records are associated with "
            "the authenticated student's unique ID in MySQL, ensuring learner progress remains completely isolated and does not transfer "
            "between student accounts or cross over into different curricula."
        )
        p2.text = (
            "The visual learning map displays four distinct stage states: Locked, Available, In Progress, and Completed. "
            "A level is Available when all prerequisite levels are completed (Level 1 is Available by default). "
            "Inside the application, the multi-step lesson interface (LEARN, SEE, THINK, TRY) represents an active learning session; "
            "because the MySQL database schema does not include a dedicated 'in_progress' column, within-lesson step progression is managed as "
            "temporary client-side state. Permanent progression occurs upon verified lesson completion: the lesson ID is appended to the "
            "student's 'completed_lesson_ids' JSON array in the 'progress' table, '+10 XP' is awarded, and when all lessons in a level are finished, "
            "the level ID is added to 'completed_level_ids', automatically transitioning the subsequent level from Locked to Available. "
            "Unsaved scratchpad code within an uncompleted lesson resets upon session termination, whereas all verified lesson completions, "
            "unlocked levels, and XP permanently persist in MySQL across logouts and devices."
        )
        break

# -------------------------------------------------------------
# 2. Update Section 3.8: Implementation of the Proposed Solution
# -------------------------------------------------------------
print("Updating Section 3.8...")
for i, p in enumerate(doc3.paragraphs):
    if "3.8 Implementation of the Proposed Solution" in p.text:
        # Remove or update the note paragraph
        note_p = doc3.paragraphs[i+1]
        if "[CK3 Note]" in note_p.text or "Implementation evidence status" in note_p.text:
            note_p.text = (
                "The CodeKid platform has been fully implemented and verified as a modern full-stack web application. "
                "The backend is developed with Laravel 11.43 running on PHP 8.2+ with a MySQL 8.0 relational database, "
                "providing token-authenticated RESTful APIs via Laravel Sanctum. The frontend is built with Vue 3 (Composition API), "
                "TypeScript, Tailwind CSS v4, Google Blockly core v13.2.1, CodeMirror 6, and a customized CodeKid Execution Engine. "
                "The complete implementation source code, database migrations, and test suites have been verified directly in the working project."
            )
            note_p.style = 'Normal'
        break

for i, p in enumerate(doc3.paragraphs):
    if "3.8.1 Database Implementation" in p.text:
        doc3.paragraphs[i+1].text = (
            "The CodeKid persistence layer is implemented in MySQL 8.0 using the InnoDB storage engine for ACID compliance and "
            "referential integrity. The database schema consists of 11 verified tables: 'users' (authentication credentials, email, role, and age group), "
            "'child_profiles' (learner nicknames and preferences), 'levels' (ordered curriculum stages for Kid and Teen tracks), "
            "'lessons' (multi-step learning content and quizzes), 'progress' (student level tracking, JSON completed lesson/level arrays, and XP), "
            "'projects' (saved learner programming projects across the four engine environments), 'project_blocks' (serialized Blockly workspace XML/JSON), "
            "'achievements' and 'user_achievements' (gamification badges), 'certificates' (verifiable completion certificates with SHA-256 validation), "
            "and 'challenges' / 'challenge_attempts'. Inspection of the production MySQL database confirms a verified inventory of 17 user records: "
            "14 active students, 1 system administrator, and 2 restricted legacy teacher accounts retained for relational data integrity."
        )
        break

for i, p in enumerate(doc3.paragraphs):
    if "3.8.2 Database Relations and Integrity" in p.text:
        doc3.paragraphs[i+1].text = (
            "Referential integrity is enforced at the database level through explicit foreign key constraints with ON DELETE CASCADE policies, "
            "linking 'progress.user_id', 'projects.user_id', 'child_profiles.user_id', and 'user_achievements.user_id' directly to 'users.id'. "
            "Duplicate completions are prevented by database unique indexes on '(user_id, achievement_id)' and '(user_id, certificate_code)'. "
            "At the application layer, Laravel Sanctum token middleware enforces strict data ownership: students can only query and mutate their own "
            "projects and progress. Non-admin users are strictly denied administrative access via the 'EnsureUserIsAdmin' middleware. "
            "Regarding the two historical legacy teacher accounts (User IDs 2 and 14), all former teacher endpoints ('/api/teacher/*') have been "
            "retired, and attempts to access administrator routes return '403 Forbidden', as proven by automated regression test suites."
        )
        break

for i, p in enumerate(doc3.paragraphs):
    if "3.8.3 GUI Implementation" in p.text:
        doc3.paragraphs[i+1].text = (
            "The graphical user interface is implemented as a responsive Vue 3 Single Page Application featuring full English and Arabic "
            "bilingual support with automated RTL layout adaptation. The interface provides two age-tailored environments: "
            "the Kid interface (ages 7–10) employs vibrant color schemes, rounded card layouts, gamified achievement badges, and simplified "
            "visual block categories; the Teen interface (ages 11–14) incorporates a refined dark theme, CodeMirror 6 syntax highlighting for C++ "
            "commands, and algorithmic challenges. The project workspace provides four specialized execution environments: "
            "(1) Maze Builder with grid navigation and collision detection; (2) Drawing App with turtle vector geometry and pen controls; "
            "(3) Interactive Story featuring scene backgrounds, character dialogue, and multi-choice decision branching; and "
            "(4) Blank Canvas featuring 2D game objects, collectible coins, score variables, and real-time step visualization. "
            "The frontend is configured as an installable Progressive Web App (PWA) with Service Worker asset caching (31 precached assets) "
            "and Workbox NetworkOnly policies protecting private student API endpoints."
        )
        # Clear note paragraph if present
        if i+2 < len(doc3.paragraphs) and "[CK3 Note]" in doc3.paragraphs[i+2].text:
            doc3.paragraphs[i+2].text = (
                "Application interface verification has been performed across standard desktop viewports and mobile viewports (375px and 390px), "
                "confirming responsive tab switching (Code/Preview), sticky bottom control bars, and zero horizontal overflow."
            )
            doc3.paragraphs[i+2].style = 'Normal'
        break

for i, p in enumerate(doc3.paragraphs):
    if "3.8.4 Interoperability and Component Integration" in p.text:
        doc3.paragraphs[i+1].text = (
            "The platform integration connects user interactions directly from the browser to the database through a clean pipeline: "
            "User UI Action → Blockly Workspace / CodeMirror → BlockParser / TextParser AST Generation → CodeKid ExecutionEngine Step Loop → "
            "DOM / Canvas Visualizer → Laravel REST API (/api/progress, /api/projects) → MySQL Database Persistence. "
            "For example, when a student completes the TRY coding step in Lesson 1, the Blockly workspace generates a structured command AST; "
            "the ExecutionEngine executes each instruction with discrete state tracking; upon successful task completion, the frontend transmits "
            "a POST request to '/api/lessons/1/complete'; the Laravel controller validates the submission, updates the progress record, and commits "
            "'+10 XP' and the completed lesson ID to MySQL within a database transaction, returning the updated journey state to unlock Level 2."
        )
        break

# -------------------------------------------------------------
# 3. Update Section 3.9: Testing Using Standard Methods
# -------------------------------------------------------------
print("Updating Section 3.9...")
for i, p in enumerate(doc3.paragraphs):
    if "3.9 Testing Using Standard Methods" in p.text:
        doc3.paragraphs[i+1].text = (
            "Testing for CodeKid was conducted using formal, industry-standard verification methods spanning unit, integration, security regression, "
            "automated browser acceptance, and accessibility auditing. All tests were executed on the actual application codebase in an authenticated "
            "test environment (Laravel 11.43 / PHP 8.2 / MySQL 8.0 backend; Vue 3 / Vite frontend; Playwright Edge Chromium and axe-core automation). "
            "Automated test executions dated 24 October 2026 confirmed: (1) Laravel PHPUnit test suite: 50 passed (185 assertions); "
            "(2) Security regression tests: 36 passed (113 assertions) including 10 dedicated legacy teacher account lockdown tests; (3) Frontend Vitest suite: 28 passed (8 test files); "
            "(4) Production Vite/PWA build: successfully compiled with 31 precached assets and NetworkOnly API routing; and (5) Playwright acceptance suite: 7 passed, 1 unresolved."
        )
        break

for i, p in enumerate(doc3.paragraphs):
    if "3.9.1 Test Plan" in p.text:
        doc3.paragraphs[i+1].text = (
            "The test plan evaluated five primary quality dimensions: (1) Functional Progression: verifying lesson completion, XP accumulation, "
            "and level unlocking; (2) Coding Engine Execution: evaluating Blockly block connection, C++ text parsing, step-by-step animation, "
            "syntax error reporting, and the 1,000-step infinite loop safeguard; (3) Persistence & Security: verifying project save/reopen equality, "
            "session restoration across logouts, password hashing, and role-based access control; (4) Mobile Usability: verifying responsive layouts "
            "at 375px (iPhone SE) and 390px (iPhone 12/13/14); and (5) Accessibility: executing automated axe-core audits and interactive keyboard "
            "navigation walkthroughs on authentication and dashboard views across English and Arabic locales. Testing was conducted on Windows 11 using Microsoft Edge (Chromium headless) via Playwright."
        )
        break

# -------------------------------------------------------------
# 4. Update Table 9: Acceptance Test Cases
# -------------------------------------------------------------
print("Updating Table 9 (Test Cases)...")
t9 = doc3.tables[9]

test_case_updates = [
    # (Row index, ID, Function, Input/action, Expected, Actual, Status)
    (1, "TC-01", "Student login & path routing", "Log in as valid Kid student", 
     "Kid profile displayed; 12-level Kid learning path routed with sequencing focus.", 
     "Dashboard loaded with Kid age-group banner; 12 levels rendered; Level 1 unlocked.", "PASS"),
    (2, "TC-02", "Age-group separation", "Log in as valid Teen student", 
     "Teen profile displayed; 16-level Teen path loaded; no cross-group state leakage.", 
     "Teen dashboard displayed with 16 advanced levels; C++ editor options active; zero stale Kid data.", "PASS"),
    (3, "TC-03", "Invalid credentials rejection", "Submit incorrect password", 
     "Authentication denied; 422/401 HTTP response; clear error message; session blocked.", 
     "Login rejected with 'These credentials do not match our records.'; token not issued.", "PASS"),
    (4, "TC-04", "Blockly execution in Blank Canvas", "Connect 'Repeat 3' + 'Move hero by X:10, Y:0' blocks and Execute", 
     "Blocks parsed into REPEAT command; hero moves +30px on X axis; status becomes COMPLETED.", 
     "Hero advanced from (X:50, Y:150) to (X:80, Y:150) (+30px delta); status COMPLETED with 0 errors.", "PASS"),
    (5, "TC-05", "Invalid program & safeguard", "1) Malformed syntax unknownAction(); 2) 1,500-step loop", 
     "1) Rejected with line error; 2) Safely halted at 1,000 steps with TOO_MANY_STEPS banner; UI responsive.", 
     "1) Error 'Line 1: Unknown command unknownAction'; 2) Halted at step 1000 with status=ERROR, error=INFINITE_LOOP; Reset restored READY.", "PASS"),
    (6, "TC-06", "Exact project restoration", "Distinct connected blocks (Repeat 7 -> Move hero DX:42, DY:15); save; full reload", 
     "Blockly workspace restored identically; fields (TIMES=7, DX=42, DY=15) and DO connection preserved.", 
     "Blockly workspace deserialized identically: Repeat (TIMES=7) and Move Object (hero, DX=42, DY=15) connected via DO socket; structure and fields verified identical.", "PASS"),
    (7, "TC-07", "Drawing turtle execution", "Execute square drawing commands (penDown, move, turnRight)", 
     "Turtle moves; vector SVG lines drawn in canvas; bounds respected.", 
     "Square rendered on canvas with stroke lines; turtle angle updated; 0 runtime errors.", "PASS"),
    (8, "TC-08", "Interactive story branching", "Execute story choice ask() and select Forest vs Castle", 
     "Choice prompt appears; selecting option resumes engine on matching branch.", 
     "Dialogue options rendered; selection sets variable and changes scene; story completes cleanly.", "PASS"),
    (9, "TC-09", "Maze builder pathfinding", "Execute navigation blocks to reach target flag", 
     "Robot navigates grid; detects walls; triggers SUCCESS upon reaching goal.", 
     "Character reached target cell (x:4, y:3); goal reached banner displayed; status SUCCESS.", "PASS"),
    (10, "TC-10", "Progress persistence across sessions", "Complete Lesson 1; full logout; re-login same student", 
     "XP increases (+10); Level 2 unlocks; progress restored from MySQL upon re-login.", 
     "XP: 0->10; completed lessons: 0->1; Level 2 unlocked; API and UI restored identically after re-login.", "PASS"),
    (11, "TC-11", "Blank Canvas 2D stage rendering", "Execute move_object on Blank Canvas hero", 
     "Hero moves across visual 2D stage; console secondary log updated.", 
     "Character sprite position smoothly animated on 2D stage; coordinates logged in compact console.", "PASS"),
    (12, "TC-12", "Mobile viewport usability", "Test at 375px (iPhone SE) and 390px (iPhone 12/13/14)", 
     "Code/Preview tabs toggle; controls sticky and tappable; zero horizontal overflow.", 
     "Sub-tabs switch cleanly; action buttons sticky; scrollWidth <= clientWidth (0 overflow) verified.", "PASS"),
    (13, "TC-13", "Execution stopping & reset", "Click Stop during running program; click Reset", 
     "Running timeout cleared; status returns to READY; character resets to start.", 
     "Engine execution halted immediately; state restored to initial coordinates without browser hang.", "PASS"),
    (14, "ACC-01", "Automated & Keyboard accessibility", "Interactive Tab/Shift+Tab navigation and 4 axe-core scans in EN & AR", 
     "Logical Tab order; visible focus rings; Enter activation; 0 axe-core automated violations.", 
     "Tab order verified across all controls; focus rings confirmed; Enter submit works; 0 axe violations on EN/AR Login & Dashboard.", "PASS"),
    (15, "PWA-01/02", "PWA Manifest & Installation", "1) Evaluate manifest & service worker; 2) Physical phone install", 
     "1) Valid manifest and SW caching; 2) Standalone install on physical phone.", 
     "PWA-01 PASS (manifest, SW with 31 assets, NetworkOnly API rule); PWA-02 NOT VERIFIED (requires HTTPS domain).", "PASS / UNRESOLVED")
]

for row_idx, tid, func, inp, exp, act, status in test_case_updates:
    if row_idx < len(t9.rows):
        cells = t9.rows[row_idx].cells
        cells[0].text = tid
        cells[1].text = func
        cells[2].text = inp
        cells[3].text = exp
        cells[4].text = act
        cells[5].text = status
        # Highlight status cell
        if "PASS" in status and "UNRESOLVED" not in status:
            set_cell_background(cells[5], "D4EDDA") # light green
        elif "UNRESOLVED" in status:
            set_cell_background(cells[5], "FFF3CD") # light yellow
        else:
            set_cell_background(cells[5], "F8D7DA") # light red

# -------------------------------------------------------------
# 5. Update Section 3.10: Debugging and Finalization
# -------------------------------------------------------------
print("Updating Section 3.10...")
for i, p in enumerate(doc3.paragraphs):
    if "3.10 Debugging and Finalization" in p.text:
        doc3.paragraphs[i+1].text = (
            "During the development and testing cycles of CodeKid, several technical defects and architectural limitations were identified "
            "and systematically repaired. Each issue was traced to its root technical cause in the Vue components, Blockly configuration, "
            "or Laravel authorization layer, followed by automated regression verification. Table 3.11 summarizes the verified defects, "
            "the specific corrections implemented, and the retest evidence collected on 24 October 2026."
        )
        if i+2 < len(doc3.paragraphs) and "The final debugging record should name" in doc3.paragraphs[i+2].text:
            doc3.paragraphs[i+2].text = (
                "All repaired components have been re-verified through automated Playwright acceptance tests, axe-core scans, "
                "and PHPUnit security regression suites. Two operational items remain documented as unresolved pending production deployment: "
                "(1) Physical-phone PWA installation (PWA-02) requiring a public SSL/TLS origin, and (2) Administrative decision regarding "
                "the permanent database migration of the two historical legacy teacher accounts."
            )
        break

# Update Table 10 (Debugging)
print("Updating Table 10 (Debugging)...")
t10 = doc3.tables[10]

debugging_updates = [
    # (Row index, Issue, Cause & Correction, Evidence & Retest Status)
    (1, "Blank Canvas: Visual stage missing and blocks not executing.",
     "Cause: ProjectEditorView lacked Blockly movement block mappings and SVG canvas was obscured by default maze grid.\n"
     "Correction: Added codekid_repeat and codekid_move_object blocks to toolbox; rendered 2D character stage; linked ExecutionEngine to sprite coordinates.",
     "Retest Date: 24 Oct 2026\nStatus: FIXED & VERIFIED (PASS)\nEvidence: tc04_01 and tc04_02 screenshots showing +30px movement."),
    
    (2, "Runtime step limit safeguard lacked visible UI termination feedback and stalled in turbo loop.",
     "Cause: In ProjectEditorView.vue, executeNext while-loop checked engine.currentState.status === 'RUNNING', but initial status was 'READY', causing immediate exit at step 0.\n"
     "Correction: Corrected loop condition to include READY state; added visible TOO_MANY_STEPS error banner and status pill; verified engine halts at step 1000 with INFINITE_LOOP.",
     "Retest Date: 24 Oct 2026\nStatus: FIXED & VERIFIED (PASS)\nEvidence: tc05_02 screenshot displaying '⚠️ Runtime Error: TOO_MANY_STEPS' banner at step 1000; status=ERROR."),
    
    (3, "Accessibility: Critical select-name defect, color contrast violations, and missing focus styling.",
     "Cause: Language switchers lacked accessible labels; stats text (#6ba3b8 on #184554 at 3.74:1) and badges (#3b9aad at 3.27:1) failed WCAG AA; links lacked focus rings.\n"
     "Correction: Added sr-only labels and aria-label to all language selectors; adjusted contrast to >=4.5:1; added visible focus:ring indicators to interactive elements; aria-hidden on background.",
     "Retest Date: 24 Oct 2026\nStatus: FIXED & VERIFIED (PASS)\nEvidence: accessibility_axe_report.json showing 0 violations; 6 focus ring screenshots verified."),
    
    (4, "Compiler syntax error message format mismatch.",
     "Cause: TextParser.ts line 212 formatted unrecognized tokens as 'Unknown function foo()'.\n"
     "Correction: Standardized error string to 'Line X: Unknown command foo' to align with standardized acceptance specifications.",
     "Retest Date: 24 Oct 2026\nStatus: FIXED & VERIFIED (PASS)\nEvidence: tc05_01 screenshot displaying exact error banner; hero remained unexecuted."),
    
    (5, "Legacy teacher accounts in MySQL could cause authorization ambiguity.",
     "Cause: MySQL database contained 2 historical teacher accounts (User IDs 2 and 14) from an earlier prototype iteration.\n"
     "Correction: Retired all /api/teacher/* endpoints; enforced EnsureUserIsAdmin middleware; created 10 dedicated automated security regression tests asserting 403 Forbidden and 404 Not Found.",
     "Retest Date: 24 Oct 2026\nStatus: FIXED & VERIFIED (PASS)\nEvidence: LegacyTeacherAccountsTest.php (10/10 passed, 185 total PHPUnit assertions). Accounts safe.")
]

for row_idx, issue, cause_fix, ev_status in debugging_updates:
    if row_idx < len(t10.rows):
        cells = t10.rows[row_idx].cells
        cells[0].text = issue
        cells[1].text = cause_fix
        cells[2].text = ev_status
        set_cell_background(cells[2], "D4EDDA") # light green

# -------------------------------------------------------------
# 6. Update Section 3.11: Chapter Summary
# -------------------------------------------------------------
print("Updating Section 3.11...")
for i, p in enumerate(doc3.paragraphs):
    if "3.11 Chapter Summary" in p.text:
        doc3.paragraphs[i+1].text = (
            "This chapter presented the comprehensive development methodology, requirements analysis, architectural design, "
            "implementation details, and standard testing procedures for the CodeKid platform. The functional and non-functional requirements "
            "were formalized through use case, activity, sequence, and state models. The architecture integrates a Vue 3 presentation layer, "
            "an in-browser CodeKid Execution Engine, and a protected Laravel 11 / MySQL 8.0 RESTful API service. Standard verification methods—comprising "
            "Laravel PHPUnit tests (50 passed, 185 assertions), Vitest unit tests (28 passed), automated Playwright acceptance checks (7 passed), "
            "and axe-core accessibility audits (0 violations)—confirm that the system reliably enforces age-adapted curricula, executes Blockly programs, "
            "persists student progression across sessions, and protects student data integrity."
        )
        if i+2 < len(doc3.paragraphs) and "The requirements and design models provide" in doc3.paragraphs[i+2].text:
            doc3.paragraphs[i+2].text = (
                "In strict accordance with academic guidelines, this chapter concludes the specification, methodology, and verified implementation "
                "phases of the graduation project. Detailed empirical evaluations, numerical comparative metrics, and student usability survey findings "
                "are reserved for future Chapter 4 (Evaluation and Results), maintaining a rigorous boundary between methodology and system evaluation."
            )
        break

# Save updated Chapter 3
print("Saving updated Chapter 3 to:", CH3_UPDATED_PATH)
doc3.save(CH3_UPDATED_PATH)
print("Chapter 3 successfully updated and saved!")
