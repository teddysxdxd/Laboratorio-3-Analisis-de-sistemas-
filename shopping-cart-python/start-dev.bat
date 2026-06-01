@echo off
REM Script para iniciar la aplicación en Windows

setlocal enabledelayedexpansion

echo === Shopping Cart API (Python) ===

REM Crear entorno virtual si no existe
if not exist "venv" (
    echo Creando entorno virtual...
    python -m venv venv
)

REM Activar entorno virtual
echo Activando entorno virtual...
call venv\Scripts\activate.bat

REM Instalar dependencias
echo Instalando dependencias...
pip install -r requirements.txt

REM Ejecutar aplicación
echo Iniciando aplicación...
python run.py

pause
