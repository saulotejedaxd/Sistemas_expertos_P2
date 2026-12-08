@echo off
cd /d "%~dp0"
rem Preferir Python 3.13 por compatibilidad con PyAudio en Windows
py -3.13 --version >nul 2>&1
if not errorlevel 1 (
  py -3.13 p3_saulo.py
) else (
  py -3 p3_saulo.py
)
if errorlevel 1 (
  echo.
  echo No se pudo abrir. Consulta el README para instalar Python y dependencias.
  pause
)
