@echo off
echo Instalando dependencias...
pip install pyinstaller win10toast

echo Compilando pomodoro.exe...
pyinstaller --onefile --add-data "lamp.wav;." --add-data "marias.wav;." pomodoro.py

echo.
echo Listo. El exe esta en la carpeta dist\
echo Puedes mover pomodoro.exe donde quieras.
pause
