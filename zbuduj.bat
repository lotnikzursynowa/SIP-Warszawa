@echo off
cd /d "%~dp0"
py -m pip install pyinstaller || goto err
py -m PyInstaller --onefile --name SIP-Warszawa --add-data controller.html;. --add-data display.html;. --add-data boczny.html;. --add-data data.bin;. sip.py || goto err
echo Gotowe: dist\SIP-Warszawa.exe
pause
exit /b
:err
echo Blad. Sprawdz, czy Python jest zainstalowany.
pause
