@echo off
setlocal

REM Spustí Minesweeper (main.py) ze složky, kde je run.bat
cd /d "%~dp0"

REM Pokud má uživatel přiřazený python launcher (doporučeno na Windows)
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 main.py
    goto :end
)

REM Fallback na python v PATH
where python >nul 2>nul
if %errorlevel%==0 (
    python main.py
    goto :end
)

echo.
echo [CHYBA] Nenasel jsem Python (py ani python) v PATH.
echo Nainstaluj Python 3 a zaskrtni "Add Python to PATH",
echo nebo spoustej pres "py -3 main.py".
echo.
pause

:end
endlocal