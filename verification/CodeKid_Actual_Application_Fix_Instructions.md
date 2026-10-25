# CodeKid — Fix the Application FIRST, Then Update Chapter 3

**Project:** `C:\codkid`  
**Scope:** Correct confirmed defects, collect genuine acceptance evidence, and update ONLY the verified statements in Chapter 3. Preserve Chapters 1–2, all existing features and student data.

## Information already established

- Real automated test logs dated **22 October 2026**: PHPUnit **40 passed / 175 assertions**, security regression **26 passed / 103 assertions**, Vitest **27 passed / 8 files**, and production Vite/PWA build succeeded. These are baseline results; rerun after any code changes.
- Actual MySQL inventory: 14 `student`, 2 legacy `teacher`, 1 `admin`. No existing account may be deleted, reassigned or silently changed.
- The existing axe-core report is **not a clean accessibility pass**. On the pages marked login and dashboard, it reports 3 violation classes per page: `select-name` (critical, missing accessible label for the EN/AR selector), `color-contrast` (serious, e.g. 3.27:1 and 3.74:1 where 4.5:1 was expected for the inspected text), and `region` (moderate, content outside landmarks). Recheck which routes were actually scanned before using their page labels as verified facts.
- Old TC-04 Playwright captures show the **Write Code** editor for a `Repeat(3)` equivalent, not an actual Blockly program; this cannot close the specific Blockly acceptance criterion.
- The previous TC-05 step-limit capture does not visibly show a final `TOO_MANY_STEPS` message; attach a real runtime outcome or machine-readable test log.
- Earlier PWA checking verified manifest, generated service worker and caching configuration only; **physical-phone HTTPS installation remains unverified**.

## Directions for the VS Code AI

You have access to the actual application source in `C:\codkid`. You must edit the **real project**, not merely generate mockups, status summaries or report prose. Begin by checking `git status`, the app structure, installed tools and existing test setup, and create a recoverable Git checkpoint or backup. Do not commit secrets. Work in small patches and rerun relevant tests after each stage. Preserve the existing Student/Administrator authorization scope, Kid/Teen learning paths, four project environments, Vue/Laravel integrations, saved work and bilingual UI.

### 1. ACC-01 — Fix accessibility defects in the application

1. Find the actual language `<select>` component. Give it a stable accessible name (for example a localized visual `<label for="language-switcher">` or localized `aria-label`), preserve keyboard access, and ensure both English and Arabic announcements work. If using a visible icon-only selector, provide a visually-hidden `<label>`; no unlabeled controls.
2. Find the failing text elements in `accessibility_axe_report.json`: white text on `#3b9aad` at approximately 3.27:1, and `#6ba3b8` text on `#184554` at approximately 3.74:1. Adjust text/background colors to reach **at least 4.5:1** for normal text. Use a computed contrast check and do not compromise the Kid/Teen design.
3. Use semantic page landmarks: `<main>`, `<header>`, `<nav>`, `<footer>` where appropriate. Set decorative floating glyphs, background shapes and other non-informational design ornaments to `aria-hidden="true"` so they are not exposed as stray screen-reader content. Avoid placing meaningful controls outside appropriate regions.
4. Fix relevant browser warnings on login form autocomplete and ensure visible focus, keyboard tab order, labels, touch targets and readable text. Do not assert WCAG compliance based solely on automation.
5. Rerun **axe-core on the actual login and student dashboard routes**, in both languages where feasible; save timestamped original JSON, a concise findings table, and screenshots showing the corrected controls. **ACC-01 is PASS only if the defined criteria pass; show remaining violations honestly.**

### 2. TC-04 — Use the Blockly workspace, not the typed-code tab

- Open Blank Canvas as a dedicated test Student. Click **Code → Blocks**. Assemble genuine connected Blockly blocks: `Repeat 3 times { Move hero by X: 10, Y: 0 }`.
- Screenshot the **actual connected Blockly workspace** and preview **before** execution. Record the character position programmatically if possible.
- Press **Execute** in the Blockly mode; wait for the run to finish. Screenshot the **preview and, if shown, the execution log after** execution. Capture the actual initial/final position and delta, e.g. `+30` X only if observed.
- Save an automated test trace, screenshots and a direct assertion that the connected Blockly program executed. Do not substitute a typed-code screenshot or the separate Maze Builder success.

### 3. TC-05 — Capture actual execution termination

- Submit a syntactically invalid or unsupported command; save the exact error message and assert that the program did not execute.
- Run a program designed to execute **more than 1,000 supported steps** (for instance a 1,500-iteration supported movement loop). Confirm the implementation's actual step-count rule.
- Capture the **final runtime outcome**: actual `TOO_MANY_STEPS` status/error or the app's genuine equivalent, the count or guard evidence, and proof the application remained responsive. A screenshot of a red Stop button alone is not sufficient.
- Save raw runtime/Playwright logs and assertions. If the correct stop status is missing, fix the runtime or UI feedback and rerun. No manufactured screenshot text.

### 4. TC-06 — Exact saved program restoration

- Use a distinctive saved Blockly workspace or typed-code payload in a dedicated test project.
- Store pre-save text/workspace serialization and a hash; press Save, refresh the page, reopen the project, capture the post-reopen value and compare **exact content**.
- Save a before/after visual pair plus the test's equality assertion, and verify the project belongs to the test user.

### 5. TC-10 and TC-12 — Repeat acceptance checks after fixes

- TC-10: snapshot level, completed lessons and XP before/after completing one valid lesson; log out fully, sign back into the **same** test account and compare API and browser values. Capture dates and screenshots. Preserve student progress from real accounts.
- TC-12: run at **375 px and 390 px**. Verify Blocks/Write Code, Code/Preview, Execute/Stop/Reset/Save, navigation, scrolling and horizontal overflow. Use browser emulation honestly; do not claim real touch-device verification from a desktop alone.

### 6. PWA-02 — Real smartphone installation

- First verify manifest, HTTPS origin, service worker registration, authentication/logout, `NetworkOnly` API policy and lack of private response caching. Test offline cache state through browser tools with a test account.
- For the physical device test, use a **secure staging HTTPS domain** with a test database and test accounts; do not expose the development server, real child data, `.env` or production database to the internet.
- On a real Android or iPhone install CodeKid, launch in standalone mode, sign in, save/reopen a project, log out, and check that signed-out/offline access does not reveal private data. Save device model, OS version, browser, HTTPS URL, and real screenshots/screen recording. This physical step must be carried out on a phone, not declared complete by Playwright user-agent emulation.
- If no deployment/physical phone is available, leave `PWA-02: NOT VERIFIED` and provide user-friendly exact steps to finish it. Do not mark PWA config tests as physical installation tests.

### 7. Legacy Teacher accounts — Safe, approved decision

- Verify the two historical `teacher` records in MySQL. Inspect application authorization paths, migrations/role constraints and dependencies **without displaying personal data in reports or logs**.
- Verify both legacy accounts have **no Teacher privileges and cannot access Admin endpoints**. Write and run regression tests for their effective denied permissions.
- Do not delete, deactivate, reassign or convert either record without explicit approval. Present a recommendation with safe options (retain as disabled historical accounts, deactivate after review, or planned migration with mapping and rollback). If no decision is approved, document that the final application exposes Student and Administrator roles while legacy rows remain restricted; do not claim a database-only two-role enum.
- If authorized later, implement a reversible, tested migration with a backup, transaction/rollback plan and zero data loss.

### 8. Learning state — Verify behavior

- Inspect the progress schema and frontend state computation. There is **no dedicated persisted `In Progress` column** in the collected schema. Verify how Locked, Available, Completed are computed from prerequisites/completion records, and whether In Progress is temporary UI state.
- Test opening an unfinished lesson then navigating away, refreshing, logging out/in. Document which details are actually retained rather than assuming full resumption.

### 9. Collect ORIGINAL evidence and disclose real test outcomes

- Preserve the **Playwright `.spec.ts`/`.spec.js` source file** used to generate acceptance evidence; tests must not exist solely as screenshot names or summary JSON.
- Save timestamped original Playwright runner output, `acceptance_summary.json`, updated `accessibility_axe_report.json`, browser/runtime logs, screenshots, new PHPUnit/Vitest/security logs, and build output. Keep each file's original contents; do not rewrite runner logs to make results look successful.
- For every test provide: ID, date/time with timezone, environment, exact actions/input, expected result, observed result, PASS/FAIL/NOT VERIFIED, supporting file/path. Preserve failed test evidence.
- Run `php artisan test` in an isolated test database, frontend Vitest, frontend production build, and targeted Playwright tests. No destructive database reset on the real CodeKid database.

### 10. Update the report ONLY AFTER verifying the fixed application

Use the existing full Chapters 1–3 DOCX. **Do not rewrite Chapters 1 and 2**. Update only Chapter 3 based on real source/test evidence:

- **3.7.5:** Explain derived Locked/Available/Completed states and temporary In Progress; correctly distinguish saved completion data from unsaved editor/session state.
- **3.9:** Keep methods, environment, test design, acceptance criteria, evidence index and concise implementation verification. Correct ACC-01 and PWA-02 status based on actual results. Cite specific new logs/screenshots.
- **3.9.5 / chapter boundary:** Keep detailed numerical comparisons, extended test outcomes and system evaluation for **future Chapter 4**, which is **not part of this Chapters 1–3 submission**. Do not add Chapter 4 now.
- **3.10:** Explain the exact defects repaired, affected source files, retest dates, rerun evidence and real PASS/FAIL status. Never call an unexecuted case fixed.
- ER figures should remain tied to the verified MySQL inventory, with honest legacy-role exceptions; no invented schema relationships.
- Render the DOCX to PDF and check diagrams, page breaks, captions, screenshot readability, references and preserved sections.

## Required deliverables

1. `CODEKID_APPLICATION_FIXES.md` — source files changed, concise before/after diff descriptions.
2. `CODEKID_FINAL_ACCEPTANCE_RESULTS.md` — one row per real test and evidence path.
3. `CodeKid_Final_Actual_Evidence/` — original scripts, logs, genuine screenshots, accessibility JSON and any staging-phone evidence.
4. Corrected full Chapters 1–3 **DOCX and PDF**, produced **only after** the application repairs and reruns.
5. A short **remaining-issues** report. Any unperformed real-phone test or unapproved Teacher account migration stays clearly marked unresolved.

**Stop and ask for explicit approval only for destructive data/account changes, deploying to a public internet origin, purchasing a service, or modifying real user data.** Otherwise implement and test as much as possible in the existing project and return concrete evidence, not just another recommendation list.
