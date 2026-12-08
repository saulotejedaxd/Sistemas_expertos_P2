@echo off
chcp 65001 >nul
cd /d "%~dp0"
py -3 p3_saulo.py --demo
if errorlevel 1 pause
