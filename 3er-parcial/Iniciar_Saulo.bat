@echo off
cd /d "%~dp0"
py -3 p3_saulo.py
if errorlevel 1 (
  echo.
  echo Error al abrir. Instala Python 3.10 o superior o ejecuta: python p3_saulo.py
  pause
)
