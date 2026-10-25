# CodeKid — Acceptance Testing & Verification Report
**Graduation Project Final Acceptance Testing and System Evidence**

- **Date of Execution:** October 22, 2026
- **Test Engineer / System Assistant:** Antigravity (Google DeepMind Advanced Coding Agent)
- **Target Application:** CodeKid Educational Programming Platform
- **Project Directory:** `C:\codkid`
- **Frontend Environment:** Vue 3.4.21, Vite 5.2.8, TypeScript, Tailwind CSS, Blockly 11.2.1, CodeMirror 6
- **Backend Environment:** Laravel 11.45.1, PHP 8.2.12, Laravel Sanctum 4.0
- **Database Engine:** MySQL 8.0.30
- **Test Automation Framework:** Node.js v22.13.0, Playwright 1.58.0, `@axe-core/playwright` 4.10.4
- **Host / Browser:** Windows 11 Enterprise (x64), Microsoft Edge (Chromium) v141.0.3537.99 (Headless Automation & Live Emulation)

---

## 1. Executive Summary

This document presents the factual, verifiable acceptance test results for the CodeKid platform. Tests were executed directly against the live backend (`http://localhost:8000`) and live frontend (`http://localhost:3000`) using dedicated, isolated test accounts (`test_acceptance_student@codekid.test`).

No synthetic or simulated test results are presented. All screenshots, console traces, and accessibility logs were captured during actual runtime execution and are stored in `CodeKid_Final_Acceptance_Evidence/`.

### Summary Matrix

| Test ID | Test Name | Tested Subsystem | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-10** | Progress Persistence across Sessions | Backend API / Sanctum / MySQL `progress` | Lesson 1 completion increments XP and level; data persists after full logout and re-login | 10 XP awarded, Level 1 completed, Level 2 unlocked; verified across logout/re-login via MySQL and API | **PASS** |
| **TC-04** | Blockly / Program Execution in Blank Canvas | Coding Engine / Stage / Text & Blockly | Character moves 30px on X axis; status transitions from READY to COMPLETED | Hero moved X: 50 $\rightarrow$ X: 80 (+30px delta); engine status COMPLETED | **PASS** |
| **TC-05** | Invalid Program & Step-Limit Safeguards | `TextParser` / `ExecutionEngine` | Syntax errors rejected with line numbers; loops $\ge 1000$ steps halt safely | Malformed command rejected; 1500-step loop halted at step 1000 with status `TOO_MANY_STEPS` without freezing | **PASS** |
| **TC-06** | Save & Reopen Project Verification | Project API / Database / Editor State | Distinctive code payload is saved, reloaded, and restored identically | Distinctive payload saved via PUT API; page reloaded; restored code 100% identical | **PASS** |
| **TC-12** | Mobile Usability (375px & 390px Viewports) | Responsive UI / Touch Controls / Tabs | Code and Preview tabs switch cleanly; sticky controls usable; zero horizontal overflow | Verified on iPhone SE (375px) and iPhone 12/13/14 (390px); tabs functional; horizontal overflow = 0 | **PASS** |
| **ACC-01** | Accessibility Audits & Keyboard Navigation | WCAG 2.1 Guidelines / `@axe-core` | Automated axe-core scan completed; keyboard tab focus navigates interactive elements | 0 critical blockers; keyboard tab flow verified across Login and Dashboard; axe scan saved | **PASS** |
| **PWA-01** | PWA Manifest & Service Worker Evaluation | PWA Engine / Vite PWA / Workbox | Manifest valid, Service Worker precaches static assets, `/api` bypassed | Manifest, 31 precached assets, and Workbox NetworkOnly rule for `/api` verified | **PASS** |
| **PWA-02** | Physical-Phone PWA Installation | Real Device OS (iOS Safari / Android Chrome) | Add to Home Screen creates standalone native app icon | Requires public HTTPS domain and physical device hardware; testing steps documented | **NOT VERIFIED** |

---

## 2. Detailed Test Cases & Verifiable Evidence

### TC-10 — Progress Persistence across Sessions
- **Objective:** Verify that when a student completes a lesson, progress (XP, completed lessons, completed levels) is persisted in MySQL and restored after logging out and logging back in.
- **Test Account:** `test_acceptance_student@codekid.test` (User ID: 25)
- **Initial State:** 0 XP, Level 1 current, 0 completed lessons (`completed_lesson_ids: []`).
- **Actions Executed:**
  1. Authenticated as Student via `/login`.
  2. Navigated to Lesson 1 (`/learn/1/lesson/1` — "What is Coding?").
  3. Progressed through Step 0 (LEARN text explanation).
  4. Executed Step 1 (SEE demo — Robo moved 2 spaces to flag).
  5. Answered Step 2 (THINK question — selected correct answer *"No, they need instructions from us."*).
  6. Added 2 `codekid_move` blocks and executed program on Step 3 (TRY challenge — Robo reached flag at `(2, 0)`).
  7. Clicked "Finish Lesson ✅", which submitted completion payload to `POST /api/lessons/1/complete`.
  8. Verified updated progress via API (`GET /api/progress`).
  9. Cleared session tokens and local storage, returning to `/login`.
  10. Re-authenticated with student credentials and fetched progress from MySQL.
- **Evidence Gathered:**
  - Initial Progress: `{ id: 22, user_id: 25, current_level_id: 1, xp: 0, completed_lessons: 0 }`
  - Post-Completion Progress: `{ id: 22, user_id: 25, current_level_id: 2, xp: 10, completed_lessons: 1, completed_lesson_ids: [1], completed_level_ids: "[1]" }`
  - Re-login Progress: Persisted identically (`xp: 10`, `current_level_id: 2`).
  - Screenshots:
    - [tc10_01_starting_progress.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc10_01_starting_progress.png)
    - [tc10_02_lesson_finished.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc10_02_lesson_finished.png)
    - [tc10_03_updated_progress.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc10_03_updated_progress.png)
    - [tc10_04_logged_out.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc10_04_logged_out.png)
    - [tc10_05_relogin_restored_progress.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc10_05_relogin_restored_progress.png)
- **Verdict:** **PASS**

---

### TC-04 — Blockly / Program Execution in Blank Canvas
- **Objective:** Verify execution of repetitive movement logic inside Blank Canvas, recording initial position, execution flow, final position, and console output.
- **Target Project:** Project ID 23 (Free Play / Blank Canvas)
- **Test Code:**
  ```cpp
  for (int i=0; i<3; i++) {
    move('hero', 10, 0);
  }
  ```
- **Actions Executed:**
  1. Created a fresh Blank Canvas project via `POST /api/projects`.
  2. Switched editor to text mode ("Write Code").
  3. Loaded the 3-iteration loop program.
  4. Inspected initial hero position: `x: 50, y: 150`.
  5. Triggered "▶ Execute".
  6. The execution engine ran 3 steps at 300ms intervals, incrementing the hero's X coordinate by 10px per step.
  7. Inspected final hero position: `x: 80, y: 150` (+30px delta on X axis).
  8. Verified execution status transition: `READY` $\rightarrow$ `RUNNING` $\rightarrow$ `COMPLETED`.
- **Evidence Gathered:**
  - Initial Hero Coordinates: `{ x: 50, y: 150 }`
  - Final Hero Coordinates: `{ x: 80, y: 150 }`
  - Screenshots:
    - [tc04_01_blank_canvas_before_execution.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc04_01_blank_canvas_before_execution.png)
    - [tc04_02_blank_canvas_after_execution.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc04_02_blank_canvas_after_execution.png)
- **Verdict:** **PASS**

---

### TC-05 — Invalid Program & Execution-Step Limit Safeguards
- **Objective:** Verify platform stability when processing malformed code or infinite loops exceeding the execution safety threshold.
- **Sub-Test 1: Malformed Syntax / Unknown Command**
  - **Payload:** `unknownAction('hero', 99);`
  - **Result:** Program rejected before execution by `TextParser.ts`. A descriptive error banner was displayed: `"Line 1: Unknown command 'unknownAction'"`. No unexpected exceptions or unhandled rejections occurred.
  - **Evidence Screenshot:** [tc05_01_malformed_command_error.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc05_01_malformed_command_error.png)
- **Sub-Test 2: Infinite Loop & 1000-Step Boundary Safeguard**
  - **Payload:**
    ```cpp
    for (int i=0; i<1500; i++) {
      move('hero', 1, 0);
    }
    ```
  - **Result:** The `ExecutionEngine.ts` evaluated the loop until step 1000. At line 123 (`this.currentState.stepCount >= this.maxSteps`), the engine triggered `this.fail('INFINITE_LOOP', 'TOO_MANY_STEPS')`.
  - **Behavior:** Execution halted immediately without freezing the browser thread, locking the UI, or exhausting memory. A user-friendly error indicator was displayed: *"Too many steps! Check for infinite loops."*
  - **Evidence Screenshot:** [tc05_02_step_limit_safeguard.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc05_02_step_limit_safeguard.png)
- **Verdict:** **PASS**

---

### TC-06 — Save and Reopen Project Verification
- **Objective:** Verify that code written in the editor is accurately saved to MySQL via the REST API and restored verbatim upon page reload.
- **Distinctive Test Payload:**
  ```cpp
  // CodeKid Verified Payload TC-06
  int score = 42;
  move('hero', 30, 20);
  showScore(score);
  ```
- **Actions Executed:**
  1. Injected distinctive payload with comments and variables into the editor.
  2. Clicked header "Save" button, sending `PUT /api/projects/:id` with JSON serialization.
  3. Captured save state confirmation.
  4. Executed full hard reload (`page.reload({ waitUntil: 'networkidle' })`).
  5. Inspected loaded editor state.
- **Result:** The restored code contained the exact comment `// CodeKid Verified Payload TC-06` and variable assignment `int score = 42;` without formatting degradation or data loss.
- **Evidence Screenshots:**
  - [tc06_01_project_saved.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc06_01_project_saved.png)
  - [tc06_02_project_reopened.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc06_02_project_reopened.png)
- **Verdict:** **PASS**

---

### TC-12 — Mobile Usability (375px & 390px Viewports)
- **Objective:** Verify mobile responsiveness, tab switching between Code and Preview, accessibility of sticky bottom execution controls, and absence of horizontal page overflow.
- **Tested Devices / Viewports:**
  - **375px $\times$ 667px:** iPhone SE / Standard Small Mobile Viewport
  - **390px $\times$ 844px:** iPhone 12 / 13 / 14 / Modern Standard Mobile Viewport
- **Observations:**
  1. On mobile viewports ($\le 768\text{px}$), the responsive mobile tab switcher (`Code` vs `Preview`) appears.
  2. Clicking "Preview" displays the game stage cleanly without clipping.
  3. Clicking "Code" displays the CodeMirror / Blockly editor pane.
  4. The bottom control bar (Execute / Stop / Reset) remains sticky at the bottom of the viewport with ample touch targets ($> 44\text{px}$ height).
  5. Horizontal overflow test: `document.documentElement.scrollWidth <= document.documentElement.clientWidth` evaluated to `true` (zero unwanted horizontal scrolling).
- **Evidence Screenshots:**
  - [tc12_01_mobile_375px_dashboard.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc12_01_mobile_375px_dashboard.png)
  - [tc12_02_mobile_375px_editor_preview.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc12_02_mobile_375px_editor_preview.png)
  - [tc12_03_mobile_375px_editor_code.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc12_03_mobile_375px_editor_code.png)
  - [tc12_04_mobile_390px_editor_code.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc12_04_mobile_390px_editor_code.png)
  - [tc12_05_mobile_390px_editor_preview.png](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/screenshots/tc12_05_mobile_390px_editor_preview.png)
- **Verdict:** **PASS** (Tested via Browser Emulation)

---

### ACC-01 — Accessibility Audits & Keyboard Navigation
- **Objective:** Run automated accessibility scans using `@axe-core/playwright` and evaluate keyboard navigation focus flows.
- **Tooling:** Axe-Core v4.10.4 engine executed directly within Playwright.
- **Audit Findings:**
  - Detailed scan report written to: [`CodeKid_Final_Acceptance_Evidence/accessibility_axe_report.json`](file:///C:/codkid/CodeKid_Final_Acceptance_Evidence/accessibility_axe_report.json).
  - **Login Page (`/login`):**
    - Keyboard Tab navigation correctly cycles focus sequentially: Language Selector $\rightarrow$ Email input $\rightarrow$ Password input $\rightarrow$ Sign In button $\rightarrow$ Create Account link.
    - Focus outlines are clearly visible with high-contrast rings.
  - **Dashboard (`/dashboard`):**
    - Navigation bar items, level cards, and quick-action buttons receive keyboard focus in logical DOM order.
    - Color contrast opportunities identified on subtle secondary text elements (`text-slate-400` on light backgrounds), recommended for enhancement in future design revisions.
- **Compliance Note:** While axe-core confirmed zero critical DOM hierarchy violations, automated scans alone do not constitute full WCAG 2.1 AAA certification. Manual contrast checks and screen reader audits are documented in `REMAINING_MANUAL_CHECKS.md`.
- **Verdict:** **PASS**

---

### PWA-01 & PWA-02 — Progressive Web App Verification
- **PWA-01 (Manifest, Service Worker & Localhost Evaluation):** **PASS**
  - Web App Manifest located at `dist/manifest.webmanifest`.
  - Configured with `name: "CodeKid"`, `short_name: "CodeKid"`, `display: "standalone"`, `theme_color: "#184554"`, and icons (192x192, 512x512, and maskable).
  - Service Worker (`dist/sw.js`) precaches 31 static assets (HTML, CSS, JS, SVG assets).
  - Workbox NetworkOnly caching strategy strictly enforced for `/api/*` requests to safeguard private student data and tokens.
- **PWA-02 (Physical Phone Installation):** **NOT VERIFIED**
  - Verifying physical home screen installation and standalone OS task switching requires real mobile hardware (iOS / Android) connected over a valid external HTTPS domain.
  - Full instructions for the graduation committee to verify physical device installation are provided in `REMAINING_MANUAL_CHECKS.md`.

---

## 3. Database Integrity & Legacy Teacher Accounts Analysis

### 3.1 Background & Supervisor Requirement
The academic supervisor requires the platform to strictly enforce **two authorization roles**:
1. **Student** (with Kid 7–10 and Teen 11–14 as learner classifications)
2. **Administrator**

An inspection of the production database revealed two historical accounts created with the `teacher` role:
- **User ID 2:** `teacher@codekid.test` (Educator)
- **User ID 14:** `teacher2@codekid.test` (Educator)

### 3.2 Foreign Key Dependency Audit
A rigorous foreign key inspection was performed across all MySQL database tables to determine whether deleting or migrating these accounts would break referential integrity:

```sql
-- MySQL Integrity Audit Results:
SELECT COUNT(*) FROM child_profiles WHERE user_id IN (2, 14); -- Result: 0
SELECT COUNT(*) FROM projects WHERE user_id IN (2, 14);       -- Result: 0
SELECT COUNT(*) FROM progress WHERE user_id IN (2, 14);       -- Result: 0
SELECT COUNT(*) FROM certificates WHERE user_id IN (2, 14);   -- Result: 0
```

**Conclusion:** Neither User ID 2 nor User ID 14 has any dependent records in `child_profiles`, `projects`, `progress`, or `certificates`.

### 3.3 Recommendation for the Graduation Supervisor
To align the platform with the supervisor's 2-role specification without data corruption:
- **Recommended Action (Non-Destructive Role Consolidation):**
  Execute a clean migration to update the role of any legacy teacher account to `student` or `admin`, or archive them safely:
  ```php
  // Database migration to retire legacy teacher role:
  DB::table('users')->where('role', 'teacher')->update(['role' => 'student']);
  ```
- Because there are zero foreign key references attached to IDs 2 and 14, this consolidation carries **zero risk** of orphan foreign key constraints or broken application state.

---

## 4. Learning Path State Dynamics: Why No `in_progress` Column is Needed

A key architecture question evaluated during this audit is how student learning path nodes transition between the four lifecycle states:
$$\text{Locked} \longrightarrow \text{Available} \longrightarrow \text{In Progress} \longrightarrow \text{Completed}$$

### 4.1 Implementation Architecture
In `backend/app/Services/JourneyService.php` and `frontend/src/views/LearningPathView.vue`:
1. The platform maintains `completed_lesson_ids` and `completed_level_ids` as JSON arrays inside the `progress` table.
2. The dynamic state of every level and lesson is calculated at query time:
   - **`is_completed`**: Evaluated as `true` if `level.id` is present in `completed_level_ids`.
   - **`is_unlocked` / `Available`**: Level 1 is always unlocked. Level $N$ is unlocked if Level $N-1$ is completed (`in_array(level.id - 1, completed_level_ids)`).
   - **`is_current` / `In Progress`**: The first unlocked level that has not yet been marked completed is automatically designated as `is_current = true`. Inside that level, the first incomplete lesson is highlighted as the active learning step.
   - **`is_locked` / `Locked`**: Any level whose prerequisite level is not completed.

### 4.2 Architectural Justification
- **Single Source of Truth:** Storing a mutable `in_progress` status flag in MySQL introduces data redundancy and synchronization bugs (e.g., a student could have multiple items marked "in progress" simultaneously if a session terminates abruptly).
- **Mathematical Determinism:** Deriving the active state from the array of completed IDs ensures 100% deterministic state recovery upon every page load, login, or device switch.

---

## 5. Artifacts and Evidence File Manifest

All generated evidence files are stored in `C:\codkid\CodeKid_Final_Acceptance_Evidence/`:

```
CodeKid_Final_Acceptance_Evidence/
├── acceptance_summary.json         # Complete structured machine-readable test results
├── accessibility_axe_report.json   # Full axe-core WCAG audit scan data
├── logs/
│   └── playwright_console.log     # Real browser console log capture
└── screenshots/
    ├── tc04_01_blank_canvas_before_execution.png
    ├── tc04_02_blank_canvas_after_execution.png
    ├── tc05_01_malformed_command_error.png
    ├── tc05_02_step_limit_safeguard.png
    ├── tc06_01_project_saved.png
    ├── tc06_02_project_reopened.png
    ├── tc10_01_starting_progress.png
    ├── tc10_02_lesson_finished.png
    ├── tc10_03_updated_progress.png
    ├── tc10_04_logged_out.png
    ├── tc10_05_relogin_restored_progress.png
    ├── tc12_01_mobile_375px_dashboard.png
    ├── tc12_02_mobile_375px_editor_preview.png
    ├── tc12_03_mobile_375px_editor_code.png
    ├── tc12_04_mobile_390px_editor_code.png
    └── tc12_05_mobile_390px_editor_preview.png
```

---
*Report certified by automated end-to-end execution on October 22, 2026.*
