@echo off
REM Script para fazer push automático no GitHub

echo ======================================
echo  Push Automático para GitHub
echo ======================================

REM Verificar se tem um repositório remoto
git remote -v > nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ❌ Erro: Você ainda não configurou o repositório remoto!
    echo.
    echo Execute isto no PowerShell ANTES:
    echo.
    echo git remote add origin https://github.com/SEU_USERNAME/landing-page-financeira.git
    echo git branch -M main
    echo.
    pause
    exit /b 1
)

echo.
echo ✓ Repositório remoto detectado
echo.

REM Status
echo Verificando status...
git status
echo.

REM Adicionar todos os arquivos
echo Adicionando arquivos...
git add .
echo ✓ Arquivos adicionados

REM Pedir mensagem de commit
set /p COMMIT_MSG="Digite a mensagem do commit (ex: Atualizar landing page): "

if "%COMMIT_MSG%"=="" (
    set COMMIT_MSG=Update landing page
)

REM Fazer commit
echo.
echo Fazendo commit...
git commit -m "%COMMIT_MSG%"

REM Push
echo.
echo Fazendo push para GitHub...
git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ✓ Push realizado com sucesso!
    echo.
    echo Verifique seu repositório em:
    echo https://github.com/SEU_USERNAME/landing-page-financeira
) else (
    echo.
    echo ❌ Erro no push! Verifique sua autenticação.
)

pause
