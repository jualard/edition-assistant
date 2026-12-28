@echo off
setlocal
title Build EditionAssistant.exe - by Jualard

echo ============================================
echo   Compilando EditionAssistant.exe (Jualard)
echo ============================================

where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python no esta instalado o no esta en el PATH.
    pause
    exit /b 1
)

if not exist ".venv" (
    echo [1/6] Creando entorno virtual...
    python -m venv .venv
) else (
    echo [1/6] Entorno virtual ya existe.
)

call .venv\Scripts\activate.bat

echo [2/6] Instalando dependencias...
python -m pip install --upgrade pip >nul
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Fallo al instalar dependencias.
    pause
    exit /b 1
)

echo [3/6] Generando icono.ico...
if not exist "icono.ico" (
    python -c "import sys; sys.path.insert(0,'.'); import app; print('Generando...'); sys.exit(0 if app.generar_icono('icono.ico') else 1)"
    if errorlevel 1 (
        echo [AVISO] No se pudo generar icono.ico. Se compilara sin icono.
    ) else (
        echo Icono generado: icono.ico
    )
) else (
    echo icono.ico ya existe.
)

if not exist "MAS_AIO.cmd" (
    echo [AVISO] No se encontro MAS_AIO.cmd en esta carpeta.
    echo         Los pasos 5 y 7 no podran ejecutarse hasta que coloques MAS_AIO.cmd aqui.
)

echo [4/6] Limpiando builds anteriores...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"

echo [5/6] Compilando ejecutable...
set ICON_ARG=
if exist "icono.ico" set ICON_ARG=--icon icono.ico

set MAS_ARG=
if exist "MAS_AIO.cmd" set MAS_ARG=--add-data "MAS_AIO.cmd;."

set ICON_DATA_ARG=
if exist "icono.ico" set ICON_DATA_ARG=--add-data "icono.ico;."

pyinstaller --noconfirm --onefile --windowed ^
    --name "EditionAssistant" ^
    --collect-all customtkinter ^
    --hidden-import customtkinter ^
    %ICON_DATA_ARG% ^
    %MAS_ARG% ^
    %ICON_ARG% ^
    --uac-admin ^
    app.py

if errorlevel 1 (
    echo [ERROR] Fallo la compilacion.
    pause
    exit /b 1
)

echo [6/6] Verificando salida...
if exist "dist\EditionAssistant.exe" (
    if exist "agregar_exclusion.bat" (
        copy /y "agregar_exclusion.bat" "dist\agregar_exclusion.bat" >nul
        echo Copiado agregar_exclusion.bat a dist\
    )
    echo.
    echo ============================================
    echo   LISTO: dist\EditionAssistant.exe
    echo ============================================
) else (
    echo [ERROR] No se genero el .exe.
)

echo.
echo El ejecutable solicitara permisos de administrador al iniciarse.
pause