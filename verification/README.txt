CodeKid — Evidence Collector for Supervisor Review
=================================================

WHAT THIS IS
These two scripts produce real, dated evidence from your own CodeKid installation.
The collector DOES NOT create fake PASS results or simulate browser screenshots.
It does not modify your migrations, schema, or student progress.

BEFORE RUNNING
1. Save both files together in one folder on your own Windows computer.
2. Check that CodeKid is located at C:\codkid (or change -ProjectRoot).
3. Check phpunit.xml uses an isolated SQLite test database. The script forces APP_ENV=testing,
   DB_CONNECTION=sqlite, DB_DATABASE=:memory: for the backend test commands.
4. Do not use this on a production server or share .env files.

RUN
Open Windows PowerShell in the extracted folder and type:
  powershell -ExecutionPolicy Bypass -File .\Collect-CodeKid-Evidence.ps1 -ProjectRoot "C:\codkid"

WHAT YOU GET
CodeKid_Evidence_<timestamp> folder:
  schema_inventory.json          current table columns, FKs, indexes + role counts (no PII)
  migration_status.log           migrations installed
  PHPUnit_full.log               real result if safe test environment verified
  PHPUnit_security.log           real SEC regression filtered result
  Vitest_full.log                real names/totals if locally installed
  frontend_build.log             actual Vite build result
  summary.json                   command return codes

WHAT STILL REQUIRES MANUAL EVIDENCE
- TC-04 Repeat(3): before and after hero position / trace, in Blank Canvas.
- TC-05 invalid command and 1000-step limit: actual stopped-state screenshots.
- TC-06 exact Blockly XML or typed code before saving and after a full refresh/reopen.
- TC-10 displayed level/XP before and after logout + new login.
- ACC-01 keyboard focus, contrast, controls, touch accessibility.
- TC-12 interaction and scroll at 375px/390px; existing screenshots prove layout only.
- PWA-01 real HTTPS install on iOS/Android; localhost HTTP won't prove real device install.

Make sure dates, devices and actual outcomes reflect what really happened.
No fake logs, fabricated tests, or synthetic screenshots should be submitted as proof.

OPTIONAL: BUILD A DATABASE ER FROM REAL SCHEMA METADATA
-----------------------------------------------------
After running the PowerShell collector, use Python (if installed):
  py .\Build-ER-From-Real-Schema.py .\CodeKid_Evidence_YYYYMMDD_HHMMSS\schema_inventory.json

Replace YYYYMMDD_HHMMSS with the folder name produced on your computer.
This generates CodeKid_Verified_Database_ER.mmd and CodeKid_Schema_Review.txt next
 to the JSON file, using only actual database metadata — no made-up relationships.
The .mmd is a Mermaid diagram file; VS Code can preview it with a Mermaid extension.
If fields or FKs are absent, the notes state that clearly rather than inventing them.
