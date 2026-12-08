@echo off
chcp 65001 >nul
cd /d "%~dp0"
rem Preferir Python 3.13 por compatibilidad con PyAudio en Windows
py -3.13 --version >nul 2>&1
if not errorlevel 1 (
  py -3.13 p3_saulo.py --demo
) else (
  py -3 p3_saulo.py --demo
)
if errorlevel 1 pause
