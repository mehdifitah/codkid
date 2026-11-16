@echo off
title CodeKid - Windows Firewall Setup
color 0A

:: Self-elevate to Administrator
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [INFO] Requesting Administrator permission...
    powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

echo.
echo ========================================================
echo    CodeKid - Automated Windows Firewall Configuration
echo ========================================================
echo.
echo [1/2] Removing any old conflicting rules...
netsh advfirewall firewall delete rule name="CodeKid Backend Port 8000" >nul 2>&1
netsh advfirewall firewall delete rule name="CodeKid Backend 8000" >nul 2>&1

echo [2/2] Opening Port 8000 for local phone connections...
netsh advfirewall firewall add rule name="CodeKid Backend Port 8000" dir=in action=allow protocol=TCP localport=8000 profile=any >nul 2>&1

echo.
echo ========================================================
echo  [SUCCESS] Port 8000 is now open on your laptop!
echo  Your phone can now connect to CodeKid without issues.
echo ========================================================
echo.
echo Press any key to close this window...
pause >nul
