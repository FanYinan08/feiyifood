@echo off
chcp 65001 >nul
title Food Knowledge Graph

echo ======================================
echo    Intangible Heritage Food Graph
echo ======================================
echo.

echo Copying static files to unpackage folder...
xcopy /E /Q /Y "d:\food\-project\zhuye\css" "d:\food\-project\zhuye\unpackage\css\" >nul 2>&1
xcopy /E /Q /Y "d:\food\-project\zhuye\js" "d:\food\-project\zhuye\unpackage\js\" >nul 2>&1
xcopy /E /Q /Y "d:\food\-project\zhuye\img" "d:\food\-project\zhuye\unpackage\img\" >nul 2>&1
xcopy /E /Q /Y "d:\food\-project\zhuye\img2" "d:\food\-project\zhuye\unpackage\img2\" >nul 2>&1
xcopy /E /Q /Y "d:\food\-project\zhuye\vd" "d:\food\-project\zhuye\unpackage\vd\" >nul 2>&1
echo Done.

echo.
echo Starting Django backend (port 8000) ...
start "Django Backend" cmd /k "cd /d d:\food\Django\backend && py -3.13 manage.py runserver 127.0.0.1:8000"

timeout /t 2 /nobreak >nul

echo Starting frontend (port 5000) ...
start "Frontend Server" cmd /k "cd /d d:\food\-project\zhuye\unpackage && npx http-server -p 5000"

echo.
echo ======================================
echo   Ready!
echo   Index:  http://localhost:5000/index.html
echo   Graph:  http://localhost:5000/knowledge.html
echo ======================================
pause
