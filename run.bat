@echo off
setlocal
title Attention Lab
cd /d "%~dp0"

echo.
echo ==========================================
echo          ATTENTION LAB - START
echo ==========================================
echo.

where py >nul 2>nul
if %errorlevel%==0 (
    set "PYTHON=py -3"
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo [ERRO] Python 3.10+ nao foi encontrado.
        echo Instala em https://www.python.org/downloads/
        echo Durante a instalacao, activa "Add Python to PATH".
        goto :fail
    )
    set "PYTHON=python"
)

if not exist ".venv\Scripts\python.exe" (
    echo [1/3] A preparar ambiente virtual...
    %PYTHON% -m venv .venv
    if errorlevel 1 goto :fail
) else (
    echo [1/3] Ambiente virtual pronto.
)

set "VENV_PY=.venv\Scripts\python.exe"

echo.
echo [2/3] A instalar o Attention Lab...
"%VENV_PY%" -m pip install -e ".[dev]"
if errorlevel 1 (
    echo [ERRO] Instalacao falhou.
    goto :fail
)

echo.
echo [3/3] A verificar os testes...
"%VENV_PY%" -m pytest
if errorlevel 1 (
    echo [ERRO] Os testes falharam. A interface nao sera iniciada.
    goto :fail
)

echo.
echo A abrir o Attention Lab no navegador...
echo Endereco local: http://127.0.0.1:8765
echo Para fechar a aplicacao, volta a esta janela e carrega CTRL+C.
echo.
"%VENV_PY%" app.py
goto :end

:fail
echo.
echo Nao foi possivel iniciar o Attention Lab.
pause
exit /b 1

:end
endlocal
