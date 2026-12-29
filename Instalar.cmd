@echo off
setlocal
cd /d "%~dp0"
set "PY=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" -X utf8 instalar.py
if errorlevel 1 (
 echo Falha. Confira as mensagens acima.
 pause
 exit /b 1
)
echo Instalado. Abra uma nova conversa local no Codex.
pause
