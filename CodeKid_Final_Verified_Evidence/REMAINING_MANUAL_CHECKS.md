# CodeKid — Remaining Manual Checks Guide
**Practical Verification Guide for the Academic Supervisor and Evaluation Committee**

This guide provides step-by-step procedures for the remaining platform checks that **cannot be fully validated through automated headless browser testing**, including physical-phone PWA installation, outdoor color contrast, and multi-touch gesture responsiveness.

---

## 1. Physical-Phone PWA Installation (PWA-02)

### Why this is marked `NOT VERIFIED` in automated tests
Automated test runners (such as Playwright running in Windows CI/headless mode) simulate viewport dimensions and user-agents, and verify the presence of the Web App Manifest (`manifest.webmanifest`) and Service Worker (`sw.js`). However, operating system-level application installation requires:
1. A physical mobile smartphone (iOS / Android).
2. A valid, publicly reachable **HTTPS domain** with a trusted SSL certificate (browsers disallow PWA installation over insecure HTTP).
3. The native OS home-screen launcher integration.

---

### Step-by-Step Testing on iOS (iPhone / iPad — Safari)

> [!NOTE]
> Apple iOS requires the use of **Apple Safari** for PWA installation. Third-party browsers on iOS (e.g. Chrome, Firefox) cannot directly trigger "Add to Home Screen" on older iOS versions.

1. **Connect & Open:**
   - Connect the iPhone to the network hosting CodeKid or open the public HTTPS deployment URL.
   - Open **Safari** and enter the URL: `https://<your-codekid-domain>/login`
2. **Inspect the In-App Prompt:**
   - On iOS, CodeKid detects the Safari browser and displays an in-app prompt guiding the student to add the app to the Home Screen.
3. **Add to Home Screen:**
   - Tap the **Share** button at the bottom of the screen (the square icon with an upward arrow $\uparrow$).
   - Scroll down the share sheet and tap **Add to Home Screen** (icon with a plus sign).
   - Verify that the app title defaults to **CodeKid** and displays the official CodeKid robot/kid logo.
   - Tap **Add** in the top right corner.
4. **Launch & Verify Standalone Mode:**
   - Return to your iPhone home screen. Locate the **CodeKid** icon.
   - Tap the icon to launch the application.
   - **Verification Checks:**
     - The app launches without the Safari top URL bar or bottom navigation toolbar.
     - The status bar theme integrates with the CodeKid color palette (`#184554`).
     - Swipe up to the iOS App Switcher: verify that CodeKid appears as an independent application card separate from Safari.

---

### Step-by-Step Testing on Android (Chrome)

1. **Connect & Open:**
   - Open **Google Chrome** on the Android device.
   - Navigate to `https://<your-codekid-domain>/login`
2. **Automatic Install Banner:**
   - After a few seconds of browsing, Chrome will evaluate the Web App Manifest and Service Worker.
   - An in-app or browser prompt stating **"Install CodeKid"** or **"Add CodeKid to Home Screen"** will appear at the bottom of the screen.
   - Alternatively, tap the **three dots menu (⋮)** in the top right and select **Install App** (or **Add to Home Screen**).
3. **Installation:**
   - Tap **Install** on the system confirmation dialog.
   - Android will download the WebAPK package in the background.
4. **Launch & Verify Standalone Mode:**
   - Tap the newly added CodeKid icon from the app drawer or home screen.
   - **Verification Checks:**
     - The splash screen renders with the `#184554` background color and CodeKid icon.
     - The app operates in true fullscreen standalone mode (no Chrome omnibox).
     - Android OS task switcher lists "CodeKid" as a distinct native app.

---

## 2. Touch Screen Usability & Gesture Ergonomics

While simulated touch events in Playwright verify coordinate clicks, testing on actual physical capacitive screens confirms:

### 2.1 Drag-and-Drop in Blockly
- **Test:** Open a lesson TRY step or Blank Canvas on the mobile phone.
- **Action:** Press and hold a block in the toolbox/flyout with a finger, then drag it onto the canvas.
- **Verification Criteria:**
  - The block follows the finger without lag or jitter.
  - The workspace does not scroll inadvertently while dragging a block.
  - Snapping sound or visual snap indicator aligns properly with neighboring blocks.

### 2.2 Pinch-to-Zoom and Pan
- **Test:** Use two fingers to pinch-to-zoom on the Blockly workspace.
- **Verification Criteria:**
  - Workspace zooms in/out smoothly without zooming the entire browser page (`viewport user-scalable` behavior).

### 2.3 Touch Target Sizing (Sticky Controls)
- **Test:** In the Project Editor on mobile, tap "▶ Execute", "⏹ Stop", and "↺ Reset".
- **Verification Criteria:**
  - Controls are at least $44 \times 44\text{px}$ in hit-box area, preventing mis-taps.
  - The controls remain anchored above the virtual keyboard or screen bottom.

---

## 3. Natural Light & Ambient Contrast Verification

Automated accessibility scanners (`axe-core`) evaluate mathematical color contrast ratios against WCAG 2.1 AA thresholds ($4.5:1$ for normal text, $3:1$ for large text). However, educational platforms for children are frequently used in bright classrooms or outdoors.

### Manual Verification Checklist:
1. **Light Mode Evaluation:**
   - View the Dashboard and Lesson Details under direct sunlight or overhead fluorescent lighting.
   - Verify that primary buttons (Blue `Next Step`, Green `Finish Lesson`) remain easily distinguishable from backgrounds.
2. **Dark Mode Evaluation:**
   - Switch theme to Dark Mode (Teen path or user profile preference).
   - Ensure the high-contrast teal accents (`#14b8a6`) and slate backgrounds (`#0f172a`) remain legible without glare.
3. **Secondary Labels:**
   - Note: Minor contrast flags identified in `accessibility_axe_report.json` pertain to secondary metadata tags (`text-slate-400`). Confirm whether children can comfortably read level descriptions without squinting.

---

## 4. Audio & Media Feedback (If Hardware Enabled)

1. **Lesson Completion Feedback:**
   - When finishing a lesson, check the confetti animation performance on mobile GPUs.
   - Verify that frame rates remain at or near 60 FPS without dropping frames or causing touch freezing.

---
*Document prepared for graduation committee review.*
