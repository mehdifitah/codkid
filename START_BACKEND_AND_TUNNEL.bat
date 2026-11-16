@echo off
title CodeKid - Backend & Mobile Tunnel Launcher
color 0B
echo ========================================================
echo        CodeKid - Starting Backend & Mobile Tunnel
echo ========================================================
echo.
echo [1/2] Starting Laravel backend on port 8000...
cd /d C:\codkid\backend
start "CodeKid Laravel Backend" cmd /k "php artisan serve --port=8000"

timeout /t 2 >nul

echo [2/2] Starting Cloudflare Mobile Tunnel...
cd /d C:\codkid
start "CodeKid Mobile Tunnel" cmd /k "cloudflared.exe tunnel --url http://localhost:8000"

echo.
echo ========================================================
echo  All services are running!
echo  Keep the two opened windows minimized while using the app.
echo ========================================================
echo.
