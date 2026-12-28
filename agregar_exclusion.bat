@echo off
setlocal
title Agregar exclusión de Windows Defender

:: Verificar permisos de administrador
net session >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Este script debe ejecutarse como administrador.
    echo Clic derecho -> "Ejecutar como administrador"
    pause
    exit /b 1
)

echo ============================================
echo   Agregando exclusión en Windows Defender
echo ============================================

:: Obtener la carpeta donde está este script
set "CARPETA=%~dp0"
set "CARPETA=%CARPETA:~0,-1%"

echo Carpeta a excluir: %CARPETA%
echo.

:: Agregar exclusión de la carpeta completa
powershell -NoProfile -Command "Add-MpPreference -ExclusionPath '%CARPETA%'"

:: Agregar exclusión del ejecutable específico (opcional)
if exist "%CARPETA%\EditionAssistant.exe" (
    powershell -NoProfile -Command "Add-MpPreference -ExclusionPath '%CARPETA%\EditionAssistant.exe'"
)

:: Agregar exclusión de la carpeta temporal donde PyInstaller descomprime
powershell -NoProfile -Command "Add-MpPreference -ExclusionPath '%TEMP%'"

echo.
echo ============================================
echo   Exclusión agregada correctamente.
echo   Ahora puedes ejecutar EditionAssistant.exe
echo ============================================
pause