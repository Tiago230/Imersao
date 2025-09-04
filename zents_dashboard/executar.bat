@echo off
cd /d "%~dp0"

echo ================================
echo VERIFICANDO AMBIENTE VIRTUAL
echo ================================

IF NOT EXIST ".venv" (
    echo Criando ambiente virtual .venv...
    python -m venv .venv
)

echo ================================
echo INSTALANDO DEPENDÊNCIAS
echo ================================
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r requirements.txt

echo ================================
echo INICIANDO DASHBOARD
echo ================================
echo. | .venv\Scripts\python.exe -m streamlit run dashboard.py

pause