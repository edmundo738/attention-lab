@echo off
setlocal
title Attention Lab - Runner
cd /d "%~dp0"

echo.
echo ==========================================
echo             ATTENTION LAB
echo ==========================================
echo.

REM Detect Python launcher (preferred) or python.exe.
where py >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=py -3"
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo [ERRO] Python nao foi encontrado.
        echo Instala Python 3.10 ou superior e activa "Add Python to PATH".
        echo https://www.python.org/downloads/
        goto :fail
    )
    set "PYTHON=python"
)

REM Create the local virtual environment only once.
if not exist ".venv\Scripts\python.exe" (
    echo [1/4] A criar ambiente virtual...
    %PYTHON% -m venv .venv
    if errorlevel 1 (
        echo [ERRO] Nao foi possivel criar o ambiente virtual.
        goto :fail
    )
) else (
    echo [1/4] Ambiente virtual encontrado.
)

set "VENV_PY=.venv\Scripts\python.exe"

echo.
echo [2/4] A instalar/actualizar o Attention Lab e as dependencias...
"%VENV_PY%" -m pip install --upgrade pip
if errorlevel 1 (
    echo [ERRO] Falha ao actualizar pip.
    goto :fail
)
"%VENV_PY%" -m pip install -e ".[dev]"
if errorlevel 1 (
    echo [ERRO] Falha ao instalar o projecto.
    goto :fail
)

echo.
echo [3/4] A executar os testes...
"%VENV_PY%" -m pytest
if errorlevel 1 (
    echo.
    echo [ERRO] Os testes falharam. A simulacao foi interrompida.
    goto :fail
)

if not exist "results" mkdir "results"

echo.
echo [4/4] A executar a simulacao...
"%VENV_PY%" -m attention_lab.cli run --seed 7 --participants 200 --steps 80 --warmup 15 --out results
if errorlevel 1 (
    echo [ERRO] A simulacao nao foi concluida.
    goto :fail
)

echo.
echo ==========================================
echo Execucao concluida com sucesso.
echo Consulta a pasta: results
echo ==========================================
echo.
pause
exit /b 0

:fail
echo.
echo A execucao foi interrompida. Le a mensagem de erro acima.
echo.
pause
exit /b 1
