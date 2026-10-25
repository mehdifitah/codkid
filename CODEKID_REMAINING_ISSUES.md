# CodeKid — Remaining Operational Considerations & Recommendations

**Date:** 24 October 2026  
**Project:** CodeKid Graduation Project (`C:\codkid`)  
**Scope:** Two operational items intentionally documented as unresolved / pending administrative action, maintaining absolute academic integrity.

---

## 1. PWA-02 — Physical-Phone PWA Installation (iOS & Android)

### Status: NOT VERIFIED (By Design)

### Rationale
Automated test runners running inside local headless browsers (Playwright, Puppeteer, Selenium) can test manifest schema validity, service worker registration, cache storage, and responsive viewport sizing, but **cannot simulate physical OS home-screen installation on real smartphones**. 

Physical phone installation has distinct platform requirements:
1. **Public HTTPS Origin:** Both Apple WebKit (iOS Safari) and Google Chromium (Android Chrome) mandate a valid public SSL/TLS certificate (issued by a recognized Certificate Authority such as Let's Encrypt). They reject PWA installation prompts over unencrypted HTTP or self-signed localhost IP addresses accessed via local LAN.
2. **Platform Heuristics:**
   - **Android (Chrome):** Requires user engagement heuristics (e.g., at least 30 seconds of user interaction, responsive design, valid icons, and fetch listener in service worker).
   - **iOS (Safari):** Does not support the `beforeinstallprompt` event. Installation requires explicit user navigation via the native Share menu $\rightarrow$ "Add to Home Screen".

### Verification Instructions for Staging / Production
Once the application is deployed to an HTTPS domain (e.g., `https://codekid.example.com`), execute the following manual checklist:

#### iOS Testing (iPhone Safari)
1. Open Safari and navigate to `https://<your-domain>/login`.
2. Tap the **Share** button in the Safari navigation bar (square with arrow pointing up).
3. Scroll down and tap **Add to Home Screen**.
4. Confirm the icon displays the CodeKid logo and title is "CodeKid".
5. Tap **Add** in the top right corner.
6. Open CodeKid from the iOS home screen:
   - Confirm it opens full-screen in standalone mode without Safari browser chrome/URL bar.
   - Confirm splash screen and `#184554` theme color.
   - Verify login, navigation, and offline precached asset loading.

#### Android Testing (Chrome)
1. Open Google Chrome and navigate to `https://<your-domain>/login`.
2. Observe the in-app install banner or tap the Chrome three-dot menu $\rightarrow$ **Install app** (or **Add to Home screen**).
3. Confirm the prompt dialog displays the 192×192 or 512×512 maskable CodeKid icon.
4. Tap **Install**.
5. Open the app from the app drawer / home screen:
   - Confirm standalone window behavior.
   - Confirm navigation bar theme matches `#184554`.
   - Verify that all `/api/*` endpoints continue to fetch live data (NetworkOnly policy) while UI assets load from the service worker cache.

---

## 2. Legacy Teacher Accounts Policy & Recommendation

### Status: RESOLVED SAFELY (Accounts Isolated; Awaiting Administrative Disposition)

### Inventory in Production MySQL Database
- **User ID 2:** `teacher@test.com` (role: `teacher`)
- **User ID 14:** `old_teacher@codekid.test` (role: `teacher`)

Inspection of related database tables confirms:
- **Projects:** 0 records owned by either teacher account.
- **Progress:** 0 records.
- **User Achievements:** 0 records.
- **Certificates:** 0 records.
- **Child Profiles:** 0 records.

### Current Security State
1. All legacy teacher endpoints (`/api/teacher/*`) have been retired and return `403 Forbidden`.
2. All administrative endpoints (`/api/admin/*`) are protected by `EnsureUserIsAdmin` middleware and return `403 Forbidden` for teacher accounts.
3. Access to other students' projects or progress returns `404 Not Found` or `403 Forbidden`.
4. The system strictly recognizes only two authorization roles: **Student** and **Administrator**.

### Administrative Recommendations
The supervisor/administrator can choose one of two options depending on institutional policy:

- **Option A (Recommended — Retain for Audit Trail):** Leave both accounts in the database as currently configured. Because all endpoints return 403/404, these accounts have zero privileges and cannot alter any student or system data, while preserving historic database foreign key consistency.
- **Option B (Permanent Database Purge):** If the supervisor prefers a completely clean two-role table, run the following safe migration query:
  ```sql
  DELETE FROM users WHERE role = 'teacher';
  ```
  *(Note: Since neither account has dependent child records in projects, progress, or certificates, this deletion will not violate foreign key constraints).*
