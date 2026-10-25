# CodeKid — Final Acceptance Test Results

**Date of Execution:** 23 October 2026  
**Environment:** Windows 11 / Node.js Playwright (Microsoft Edge Chromium Headless) / Laravel 11.43 / MySQL 8.0  
**Evidence Folder:** `C:\codkid\CodeKid_Final_Actual_Evidence`

---

## 1. Acceptance Test Matrix

| Test ID | Test Category / Title | Status | Primary Evidence Files | Summary Findings & Observed Behavior |
|---|---|---|---|---|
| **ACC-01** | Automated & Manual Accessibility Audits (axe-core) | **PASS** | `accessibility_axe_report.json`<br>`screenshots/acc01_01_login_en_accessible.png`<br>`screenshots/acc01_03_dashboard_en_accessible.png` | **0 violations** detected on Login and Student Dashboard routes across English and Arabic locales. Resolved missing label on language switcher (`select-name`), adjusted color contrast to 7.27:1 and 6.28:1 (exceeding WCAG AA 4.5:1), wrapped content in semantic landmarks (`<main>`, `<header>`), and applied `aria-hidden="true"` to decorative background elements. Tab order verified. |
| **TC-04** | Connected Blockly Program Execution in Blank Canvas | **PASS** | `screenshots/tc04_01_blank_canvas_connected_blocks_before_execution.png`<br>`screenshots/tc04_02_blank_canvas_after_execution.png` | Connected blocks (`codekid_repeat` set to 3 iterations $\rightarrow$ `codekid_move_object` for `hero` with $DX=10, DY=0$) assembled in the Blank Canvas workspace. Initial hero coordinate: $(X=50, Y=150)$. Program executed in Blockly mode; hero coordinate advanced to $(X=80, Y=150)$ (exact $+30\text{px}$ delta along X axis). Engine status transitioned to `COMPLETED` with zero errors. |
| **TC-05** | Invalid Program Handling & Step-Limit Safeguard | **PASS** | `screenshots/tc05_01_malformed_command_error.png`<br>`screenshots/tc05_02_step_limit_safeguard.png`<br>`screenshots/tc05_03_responsive_after_reset.png` | Sub-test 1: Malformed command (`unknownAction('hero', 99)`) rejected at compile time with `"Line 1: Unknown command 'unknownAction'"`; execution halted before taking steps.<br>Sub-test 2: 1,500-step loop safely halted at 1,000-step boundary with status `ERROR` (`TOO_MANY_STEPS`). Stage banner displayed `⚠️ Runtime Error: TOO_MANY_STEPS: You took too many steps to reach the goal. Can you do it in fewer steps?`. App remained responsive; Reset button restored `READY`. |
| **TC-06** | Exact Saved Program Restoration | **PASS** | `screenshots/tc06_01_project_saved.png`<br>`screenshots/tc06_02_project_reopened.png` | Distinctive code payload (`// CodeKid Verified Payload TC-06...`) saved to MySQL via `PUT /api/projects/:id` (pre-save SHA-256: `6341210781d30ca2...`). Following full page reload from clean network state, the editor restored the payload with exact character equality (post-reload SHA-256: `6341210781d30ca2...`). Project ownership verified for test student. |
| **TC-10** | Progress Persistence Across Sessions | **PASS** | `screenshots/tc10_01_starting_progress.png`<br>`screenshots/tc10_02_lesson_finished.png`<br>`screenshots/tc10_03_updated_progress.png`<br>`screenshots/tc10_04_logged_out.png`<br>`screenshots/tc10_05_relogin_restored_progress.png` | Dedicated test student completed Lesson 1 (LEARN $\rightarrow$ SEE demo $\rightarrow$ THINK quiz $\rightarrow$ TRY coding $\rightarrow$ Finish). Progress updated in MySQL: XP gained $+10$ ($0 \rightarrow 10$), completed lessons $0 \rightarrow 1$, Level 2 unlocked ($1 \rightarrow 2$). Following full token clearance and session logout, re-logging into the account accurately restored the identical progress from `/api/progress` into the Vue Dashboard. |
| **TC-12** | Mobile Usability & Viewport Testing (375px & 390px) | **PASS** | `screenshots/tc12_01_mobile_375px_dashboard.png`<br>`screenshots/tc12_02_mobile_375px_editor_preview.png`<br>`screenshots/tc12_03_mobile_375px_editor_code.png`<br>`screenshots/tc12_04_mobile_390px_editor_code.png`<br>`screenshots/tc12_05_mobile_390px_editor_preview.png` | Tested under mobile emulation at 375px (iPhone SE) and 390px (iPhone 12/13/14). The Code/Preview sub-tabs switch without layout clipping; sticky action buttons (Execute, Stop, Reset) remain accessible and touch-friendly; zero horizontal overflow detected (`document.body.scrollWidth <= window.innerWidth`). |
| **PWA-01** | PWA Manifest, Service Worker & Localhost Evaluation | **PASS** | `frontend/dist/manifest.webmanifest`<br>`frontend/dist/sw.js` | Web app manifest verified: name "CodeKid", standalone mode, theme color `#184554`, icons (192x192, 512x512, maskable). Service Worker precaches 31 assets. Workbox config enforces `NetworkOnly` for `/api/*` endpoints to protect student authentication and project records. In-app install banner and iOS Safari guide operational. |
| **PWA-02** | Physical-Phone PWA Installation (iOS & Android) | **NOT VERIFIED** | `REMAINING_MANUAL_CHECKS.md` | Verification on real smartphone hardware requires an external public HTTPS domain with SSL certificates and physical devices. Desktop browser emulation cannot substitute for physical hardware testing. Documented full testing protocol for Safari iOS (Share $\rightarrow$ Add to Home Screen) and Chrome Android (Install App) in `REMAINING_MANUAL_CHECKS.md`. |

---

## 2. Regression & Framework Test Suite Status

| Test Suite | Execution Command | Result | Assertion Count | Execution Time |
|---|---|---|---|---|
| **Laravel PHPUnit** | `php artisan test` | **47 Passed (100%)** | 182 assertions | 7.94s |
| **Security Regressions** | Filter: `test_sec_*` + `LegacyTeacherAccountsTest` | **33 Passed (100%)** | 120 assertions | Included in PHPUnit |
| **Frontend Vitest** | `npx vitest run` | **27 Passed (100%)** | 8 test files | 3.61s |
| **Production Vite Build** | `npm run build` | **Successful** | 31 PWA assets | 3.80s |
| **Playwright Acceptance** | `node tests/run_final_acceptance_suite.mjs` | **7 Passed, 1 Not Verified** | 7 test modules | ~80s |
