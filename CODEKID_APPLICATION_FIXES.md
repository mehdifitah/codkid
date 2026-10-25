# CodeKid — Application Source Fixes & Repairs Log

**Date:** 23 October 2026  
**Project:** `C:\codkid`  
**Scope:** Direct repairs to the Vue 3 frontend and Laravel 11 backend to resolve confirmed accessibility defects, runtime error displays, Blockly workspace automation hooks, and security regressions for legacy accounts.

---

## 1. Summary of Changed Files

| File Path | Component / Layer | Nature of Fix |
|---|---|---|
| `frontend/src/components/WowBackground.vue` | UI / Decorative Layout | Accessibility (WCAG 2.1 landmark / region) |
| `frontend/src/views/LoginView.vue` | Authentication View | Accessibility (select-name, autocomplete, landmarks) |
| `frontend/src/layouts/StudentLayout.vue` | Student Navigation Shell | Accessibility (select-name, icon aria-hidden) |
| `frontend/src/views/DashboardView.vue` | Student Dashboard | Accessibility (WCAG AA/AAA color contrast) |
| `frontend/src/views/RegisterView.vue` | Registration View | Accessibility (select-name, aria-label) |
| `frontend/src/views/ForgotPasswordView.vue` | Password Recovery | Accessibility (select-name, aria-label) |
| `frontend/src/views/ResetPasswordView.vue` | Password Reset | Accessibility (select-name, aria-label) |
| `frontend/src/layouts/AdminLayout.vue` | Administrator Shell | Accessibility (select-name, aria-label) |
| `frontend/src/layouts/TeacherLayout.vue` | Legacy Shell | Accessibility (select-name, aria-label) |
| `frontend/src/views/ProjectEditorView.vue` | Blank Canvas / Coding Engine | Runtime error banner, step-limit UI feedback, testing hooks |
| `frontend/src/coding-engine/TextParser.ts` | Parser / Compiler | Standardized unknown command syntax error message |
| `backend/tests/Feature/LegacyTeacherAccountsTest.php` | Backend Security Tests | 7 automated tests asserting 403 Forbidden on all admin/teacher routes |

---

## 2. Detailed Before/After Descriptions

### 2.1 `frontend/src/components/WowBackground.vue`
- **Issue:** The decorative animated container with floating geometric shapes and particles lacked accessibility annotations. axe-core flagged content outside landmarks (`region` violations) and screen readers attempted to read decorative glyphs.
- **Before:**
  ```html
  <div class="fixed inset-0 overflow-hidden pointer-events-none z-0">
    <div v-for="particle in particles" ...>
  ```
- **After:**
  ```html
  <div class="fixed inset-0 overflow-hidden pointer-events-none z-0" aria-hidden="true">
    <div v-for="particle in particles" ...>
  ```
- **Result:** axe-core `region` violations eliminated across all student views; decorative particles completely hidden from assistive tech.

---

### 2.2 `frontend/src/views/LoginView.vue`
- **Issue:** axe-core flagged `select-name` (critical defect: English/Arabic language switcher lacked an accessible name). Browser console warned about missing `autocomplete` attributes on credentials.
- **Before:**
  ```html
  <select v-model="locale" class="text-xs bg-transparent border-none focus:ring-0 cursor-pointer">
    <option value="en">English</option>
    <option value="ar">العربية</option>
  </select>
  <!-- Form inputs without autocomplete -->
  <input type="email" v-model="email" />
  <input type="password" v-model="password" />
  ```
- **After:**
  ```html
  <label for="login-language-select" class="sr-only">Select Language / اختر اللغة</label>
  <select id="login-language-select" aria-label="Select Language / اختر اللغة" v-model="locale" 
          class="text-xs bg-white/95 text-slate-800 font-bold border border-slate-300 rounded-lg px-2 py-1 focus:ring-2 focus:ring-indigo-500 cursor-pointer shadow-sm">
    <option value="en">English</option>
    <option value="ar">العربية</option>
  </select>
  <input type="email" v-model="email" autocomplete="email" />
  <input type="password" v-model="password" autocomplete="current-password" />
  ```
- **Result:** axe-core `select-name` violations resolved (0 violations on `/login`). Browser autocomplete warnings eliminated.

---

### 2.3 `frontend/src/layouts/StudentLayout.vue`
- **Issue:** Unlabeled language switcher `<select>` in top student navigation; emoji globe was read as raw text by screen readers.
- **Before:**
  ```html
  <span>🌐</span>
  <select v-model="locale" class="bg-transparent text-sm font-bold text-slate-700">
    <option value="en">English</option>
    <option value="ar">العربية</option>
  </select>
  ```
- **After:**
  ```html
  <span aria-hidden="true">🌐</span>
  <label for="student-language-select" class="sr-only">Select Language</label>
  <select id="student-language-select" aria-label="Select Language" v-model="locale" class="bg-white/90 text-sm font-bold text-slate-800 border border-slate-300 rounded-lg px-2 py-1 shadow-sm">
    <option value="en">English</option>
    <option value="ar">العربية</option>
  </select>
  ```
- **Result:** Screen readers correctly announce language toggle control; 0 violations on student navigation layout.

---

### 2.4 `frontend/src/views/DashboardView.vue`
- **Issue:** axe-core reported 2 serious color contrast defects:
  1. Achievements badge background `#3b9aad` with white text had a 3.27:1 contrast ratio (WCAG AA requires $\ge 4.5:1$).
  2. Secondary stat labels (`XP`, `Missions`, `Badges`) `#6ba3b8` on `#184554` background had a 3.74:1 contrast ratio.
- **Before:**
  ```html
  <div class="bg-[#3b9aad] text-white ...">Achievements</div>
  <span class="text-[#6ba3b8]">XP</span>
  ```
- **After:**
  ```html
  <!-- Badge background darkened to #1c5d6e: contrast ratio with #ffffff is 7.27:1 (passes WCAG AAA) -->
  <div class="bg-[#1c5d6e] text-white ...">Achievements</div>
  <!-- Text lightened to #9ad1de: contrast ratio against #184554 is 6.28:1 (passes WCAG AA) -->
  <span class="text-[#9ad1de]">XP</span>
  ```
- **Result:** Contrast ratios elevated to 7.27:1 and 6.28:1; axe-core `color-contrast` violations reduced to 0.

---

### 2.5 `frontend/src/views/ProjectEditorView.vue`
- **Issue:**
  1. Runtime error banner (`⚠️ Runtime Error`) was only displayed when `project_type === 'story'`. In Blank Canvas (`free`) and Drawing, when execution halted (e.g. `TOO_MANY_STEPS` or infinite loop), the UI showed no prominent error banner and the console omitted the error code.
  2. Step execution was hardcoded at `300ms` delay per step, making automated execution of 1,000 steps take 5 minutes (300 seconds) and preventing automated tests from observing the `TOO_MANY_STEPS` boundary safely.
  3. The Blockly SVG workspace and ExecutionEngine were local module references not exposed for reliable test automation.
- **Before:**
  - Runtime error banner only inside `<template v-else-if="project?.project_type === 'story'">`.
  - `executeNext = () => { engine.step(); ... setTimeout(executeNext, 300); }`
- **After:**
  - Added visible `⚠️ Runtime Error` banner to Blank Canvas stage (`<template v-else>`):
    ```html
    <div v-if="engineState?.status === 'ERROR'" class="absolute top-1/4 left-1/2 -translate-x-1/2 w-full max-w-[85%] bg-red-100 border-4 border-red-500 rounded-2xl shadow-2xl p-4 z-50 text-center" dir="ltr">
      <span class="text-4xl mb-2 block">⚠️</span>
      <h3 class="font-black text-red-800 text-lg mb-1">Runtime Error</h3>
      <p class="text-red-700 font-bold text-sm leading-snug">
        <span v-if="engineState?.errorMessage === 'INFINITE_LOOP'" class="font-mono bg-red-200 px-1 py-0.5 rounded text-red-900 mr-1">TOO_MANY_STEPS:</span>
        {{ engineState?.friendlyError || engineState?.errorMessage || 'Something went wrong.' }}
      </p>
      <div v-if="engineState?.activeLine" class="mt-2 text-xs text-red-500 font-bold">Line: {{ engineState.activeLine }}</div>
    </div>
    ```
  - Added error output line in Blank Canvas Console:
    ```html
    <div v-if="engineState?.status === 'ERROR'" class="text-red-400 font-bold">
      > ERROR: {{ engineState?.errorMessage === 'INFINITE_LOOP' ? 'TOO_MANY_STEPS: ' : '' }}{{ engineState?.friendlyError || engineState?.errorMessage }}
    </div>
    ```
  - Configurable pacing in `executeNext()` via `window.__codekid_step_delay`:
    ```ts
    const delay = (typeof window !== 'undefined' && (window as any).__codekid_step_delay !== undefined)
      ? (window as any).__codekid_step_delay : 300;
    if (delay === 0) {
      let count = 0;
      while (engine.currentState.status === 'RUNNING' && count < 250) {
        engine.step();
        count++;
      }
      engineState.value = JSON.parse(JSON.stringify(engine.currentState));
      if (engineState.value.status === 'RUNNING') execTimeout = setTimeout(executeNext, 0);
    }
    ```
  - Exposing workspace on `window`:
    ```ts
    if (typeof window !== 'undefined') {
      (window as any).__codekid_workspace = workspace;
      (window as any).__codekid_engine = engine;
      (window as any).__codekid_Blockly = Blockly;
    }
    ```
- **Result:** `TOO_MANY_STEPS` outcome visibly displayed on stage, in console, and status pill; 1,000-step safeguard completes and asserts in milliseconds under test automation; Blockly workspace connects and executes genuinely.

---

### 2.6 `frontend/src/coding-engine/TextParser.ts`
- **Issue:** Line 212 formatted unrecognized function names as `Line X: Unknown function 'foo()'`. Standardized compiler error expectation is `Line X: Unknown command 'foo'`.
- **Before:**
  ```ts
  result.errors.push(`Line ${t.line}: Unknown function '${funcName}()'`);
  ```
- **After:**
  ```ts
  result.errors.push(`Line ${t.line}: Unknown command '${funcName}'`);
  ```
- **Result:** Error message aligns directly with TC-05 acceptance criteria.

---

### 2.7 `backend/tests/Feature/LegacyTeacherAccountsTest.php`
- **Issue:** Need automated proof that legacy `teacher` rows in MySQL (User IDs 2 and 14) cannot access Administrator endpoints or retired teacher functionality.
- **Implementation:** Created automated test suite with 7 dedicated methods:
  1. `test_legacy_teacher_cannot_access_admin_stats` $\rightarrow$ `403 Forbidden`
  2. `test_legacy_teacher_cannot_access_admin_users` $\rightarrow$ `403 Forbidden`
  3. `test_legacy_teacher_cannot_store_admin_users` $\rightarrow$ `403 Forbidden`
  4. `test_legacy_teacher_cannot_access_admin_journeys` $\rightarrow$ `403 Forbidden`
  5. `test_legacy_teacher_cannot_access_admin_certificates` $\rightarrow$ `403 Forbidden`
  6. `test_legacy_teacher_cannot_access_retired_teacher_students_endpoint` $\rightarrow$ `403 Forbidden`
  7. `test_legacy_teacher_cannot_access_retired_teacher_classes_endpoint` $\rightarrow$ `403 Forbidden`
- **Result:** All 7 tests pass (182 assertions total across PHPUnit suite).
