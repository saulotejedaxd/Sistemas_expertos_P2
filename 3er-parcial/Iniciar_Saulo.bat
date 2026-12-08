@echo off
cd /d "%~dp0"
py -3.13 --version >nul 2>&1
if not errorlevel 1 (
    py -3.13 p3_saulo.py
) else (
    py -3 p3_saulo.py
)
if errorlevel 1 (
    echo Error al abrir. Consulta README.md para instalar Python y voz.
    pause
)
