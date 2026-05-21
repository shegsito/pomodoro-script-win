import sys
import os
import time
import threading
import msvcrt  # Windows only

# colores ANSI
PINK   = "\033[38;5;213m"  # rosa pastel
GREEN  = "\033[38;5;183m"  # morado pastel (reemplaza verde)
YELLOW = "\033[38;5;228m"  # amarillo pastel
CYAN   = "\033[38;5;219m"  # rosa claro / lavanda
BOLD   = "\033[1m"

STUDY_MINS = 25
BREAK_MINS = 5

#
def resource(filename):
    if getattr(sys, "frozen", False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, filename)

##  aqui puedes editar toodo, pona las rutas de tus sonidos y tu ascii

SOUND_STUDY = resource("lamp.wav")
SOUND_BREAK = resource("marias.wav")

KITTY_STUDY = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣤⣀⠀⠀⠀⠀⠀⠀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⠟⠉⠉⠛⢿⣦⣤⣶⡾⠿⠛⠛⠛⢿⣦⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣴⣾⠿⠿⢶⣶⣦⣤⣀⡀⢀⣀⣠⣤⣤⣤⣶⣶⡿⠁⠀⠀⠀⠀⠈⠻⣿⡁⠀⠀⠀⠀⠀⠈⣿⡆⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣸⣿⠁⠀⠀⠀⠀⠈⠙⠻⠿⠿⠛⠛⠋⠉⠉⢩⣿⠁⠀⠀⢀⣴⠶⢶⣤⣿⣷⣤⣄⡀⣀⣀⣤⣽⣧⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡟⠀⠀⠀⢸⣟⢀⣿⠟⠃⠀⠘⠻⣿⡿⠟⠛⠛⠿⣿⡄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⠛⢿⡟⠀⠀⠀⠀⠀⣻⣧⣄⠀⠀⠀⢸⣿⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢿⣧⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⢷⣦⣤⣤⣶⠿⣿⣄⠀⠀⠀⣠⣿⢃⣿⠂⠀⠀⣸⡿⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠘⣿⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠀⠀⠀⠈⠛⠿⠶⣿⡛⠙⠛⠁⠀⢀⣴⣿⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣼⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠿⣦⣤⣤⣴⠿⠋⢿⣧⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢰⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠀⠀⠀⠸⣿⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣾⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⣶⣿⡷⠶⠶⠶⠖
⠀⠀⠀⠀⠀⣿⣗⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣦⡄⠀⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀
⠀⣰⣶⣾⣿⣿⣿⣿⠿⠇⠀⠀⠀⠀⢰⣿⣷⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⠀⠀⠀⠀⠀⣰⣶⣿⣇⣀⣀⠀⠀
⠀⠉⠁⠀⢠⡾⠟⠻⢷⣆⠀⠀⠀⠀⠸⣿⡿⠀⠀⠀⠀⠀⠀⠀⢀⣠⣄⡀⠀⠀⠀⠀⠀⠀⠘⠛⠃⠀⠀⠀⠀⠀⠈⣹⣿⠉⠉⠉⠉⠀
⠀⠀⢀⣀⣾⡇⠀⠀⠀⢿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣁⣈⣿⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⣤⣴⣿⣃⠀⠀⠀⠀⠀
⢠⣾⠟⠛⠿⣿⡀⠀⠀⠘⣿⣶⣶⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⡿⠛⠛⠿⣶⡄⠀⠀
⢸⣇⠀⠀⠀⠀⠁⠀⠀⠀⠀⠀⠀⠉⠙⢿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣶⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠻⣷⣤⣀⠀⠀⠀⠀⢀⣤⣤⣤⠄⠀⠀⢻⣷⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣤⣤⣶⣾⣿⡛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠙⢿⣷⠀⠀⢰⣿⠉⠀⠀⢀⡀⠀⠈⣿⡿⠛⠿⣿⡿⠿⠿⠿⠿⠿⢿⡿⠛⠻⣿⠋⠀⣰⡿⠉⠹⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠈⣿⡆⠀⠈⢿⣦⣤⣴⠿⠃⠀⣸⣿⠁⠀⠀⠙⢷⣤⣀⣀⣀⣤⠞⠀⠀⠀⢻⣆⣴⡟⠁⣤⣼⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠙⣿⣦⠀⠀⠈⠉⠀⠀⠀⣴⣿⠃⠀⠀⠀⠀⠀⠈⠉⠉⠉⠀⠀⠀⠀⠀⠀⢩⡟⠛⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠙⠻⣷⣶⣤⣤⣴⣶⡿⠟⠛⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠁⠀⠀⠀⠈⢿⡍⠲⢤⣀⣀⣀⣀⣀⣀⣤⡴⠞⢩⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢦⣀⠀⠉⣩⣿⣍⠁⠀⣀⡴⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠀⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""

KITTY_BREAK = r"""
⠀⠀⠀⠀⡠⠒⠒⢦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⠤⢄⠀⠀⠀⠀⠀⠀⠀
⠀⣀⠤⠤⠇⠀⠀⠀⢃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣞⠀⠈⠠⣇⣀⡀⠀⠀⠀⠀
⢰⠃⠀⠀⠀⠀⠀⠀⡌⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡟⠀⠀⠀⠀⠀⠙⡆⠀⠀⠀
⠀⠣⢄⣀⠀⠀⠀⣠⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣤⣶⣶⣶⣤⣤⣾⡿⠟⠋⠻⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀⢳⠀⠀⠀⠀⢀⡰⠃⠀⠀⠀
⠀⠀⠀⠀⠉⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣾⡟⠁⠀⠈⠙⢿⣧⠀⠀⠀⠀⠸⣿⡄⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠉⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⣀⣀⣀⣀⣀⠀⣀⣤⣴⣶⣾⠿⢿⣿⠆⠀⢀⣴⣶⣮⣿⡷⣶⣦⣶⡾⠿⠿⢿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣸⣿⠛⠉⠙⠛⠛⠿⠿⠟⠛⠉⠁⠀⠀⣿⡟⠀⠀⢸⣿⣼⡟⠁⠀⠀⠙⣿⣦⡄⠀⠀⢻⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⡄⠀⠀⣉⣿⣷⡀⠀⠀⣠⣿⣻⡿⠀⢀⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣿⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠻⠿⠿⠟⠋⠙⠿⠷⢿⣿⡋⠉⠁⣠⣾⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠸⣿⣶⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠻⠿⠿⠟⠁⢻⣷⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣴⡾⣿⡟⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⡾⠿⢷⡆⠀⠀⠀⣿⣇⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⠀⠀⠀⠀⢀⣀⡀⠀⠀⠀⠀⠀⠀⠀⣀⡀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠛⣿⡟⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣿⣇⢀⣀⠀⠀⠀⠀⢰⡿⠛⠻⠇⠀⠀⠀⠀⢰⣟⠋⣻⡇⠀⣠⡶⣦⣄⠀⠀⠀⣠⣴⣿⣇⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣤⣴⡶⢿⣿⡛⠋⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣻⣽⣶⣾⣏⣀⣀⣽⣷⣶⣶⠟⠛⢿⡟⠛⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠈⠉⠀⠀⠀⢻⣷⣤⡤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⡟⢡⣶⡌⠛⢻⡛⠛⠛⠛⣻⢿⣾⠿⠻⢿⣦⡀⠀⠀⠀⡠⠖⢲⣄⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⡶⠿⠻⣿⣦⣀⣤⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣧⡘⠋⠀⠀⠀⣧⠀⢀⡾⠁⠀⠀⠻⣿⡆⣻⡇⠀⠀⠠⡁⠀⠈⠘⠚⠩⠷⡄
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣨⣿⠿⣷⣦⣤⣀⣀⣀⣀⣀⣀⣀⣀⣀⣠⣿⠏⠀⢠⣤⡄⢹⠀⣼⢁⣀⡀⠀⠀⢙⣴⡿⠃⠀⠀⠀⢣⠀⠀⠀⠀⠀⣠⠇
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⠟⠁⠀⠀⠉⠙⠛⠛⠛⠛⢛⣿⡟⣻⣿⣯⣿⣀⡀⣠⡞⣳⢻⣷⠗⢾⣍⠃⠀⠀⢸⣿⠀⠀⠀⠀⠀⠈⢣⣀⠤⠴⠚⠁⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⠀⣠⣾⠟⣿⡟⠉⠈⠉⠛⣿⣯⣶⣿⡟⠛⠚⠃⠈⢳⡀⠀⣸⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⡿⠛⣿⣿⠟⠁⠀⢿⣧⠀⠀⢀⣼⡿⠉⠁⣸⡿⠀⠀⠀⠀⠨⣧⣴⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⠖⠉⠩⠓⡄⠀⠀⠀⠀⠀⢻⣧⣼⡿⠁⠀⠀⠀⠈⢿⣧⣠⣿⠋⠀⠀⠀⢹⣿⣿⣿⣿⣿⡟⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⢀⡤⠤⠼⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⢹⣿⠃⠀⠀⠀⠀⠀⠀⠙⢿⣷⣄⣀⣀⣠⣾⠟⠛⠛⢻⡿⠻⢶⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⡎⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⣼⣿⣶⣤⣄⣀⠀⠀⠀⠀⠀⠈⠙⢻⣿⢋⣵⡿⠿⣷⣼⣧⣀⣼⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠹⣄⡀⠀⠀⠀⠀⢀⡇⠀⠀⠀⠀⠀⢰⣿⠁⠈⠉⠛⠻⠿⢿⣶⣶⣶⣤⣤⣤⣿⣿⠏⠀⠀⢸⣷⣼⡟⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠉⠉⠀⠀⠉⠉⠀⠀⠀⠀⠀⠀⠸⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⢻⣿⡟⠀⠀⠀⢸⣿⠉⢀⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢿⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣏⠀⠀⢀⣠⣾⣇⣠⣾⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠿⠷⣶⣶⣦⣤⣤⣶⡾⠿⠿⠿⠿⠛⠋⠛⠛⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
"""

BANNER = r"""
  ██████╗  ██████╗ ███╗   ███╗ ██████╗ ██████╗  ██████╗ ██████╗  ██████╗
  ██╔══██╗██╔═══██╗████╗ ████║██╔═══██╗██╔══██╗██╔═══██╗██╔══██╗██╔═══██╗
  ██████╔╝██║   ██║██╔████╔██║██║   ██║██║  ██║██║   ██║██████╔╝██║   ██║
  ██╔═══╝ ██║   ██║██║╚██╔╝██║██║   ██║██║  ██║██║   ██║██╔══██╗██║   ██║
  ██║     ╚██████╔╝██║ ╚═╝ ██║╚██████╔╝██████╔╝╚██████╔╝██║  ██║╚██████╔╝
  ╚═╝      ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝ ╚═════╝
"""

def clear():
    os.system("cls")

def banner():
    clear()
    print(CYAN + BOLD + BANNER + RESET)

def play_sound(path):
    try:
        import winsound
        winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
    except Exception:
        pass

def notify(msg, sound):
    play_sound(sound)
    try:
        from win10toast import ToastNotifier
        ToastNotifier().show_toast("Pomodoro", msg, duration=4, threaded=True)
    except Exception:
        pass

def countdown(minutes, label, color, sound_on_end):
    total = minutes * 60
    skip = threading.Event()

    def key_listener():
        while not skip.is_set() and total > 0:
            if msvcrt.kbhit():
                ch = msvcrt.getwch()
                if ch == "s":
                    skip.set()
            time.sleep(0.05)

    t = threading.Thread(target=key_listener, daemon=True)
    t.start()

    remaining = total
    while remaining > 0 and not skip.is_set():
        m, s = divmod(remaining, 60)
        print(f"\r{color}{BOLD}  {label}  --  {m:02d}:{s:02d}  (s = saltar)  {RESET}", end="", flush=True)
        time.sleep(1)
        remaining -= 1

    skip.set()
    print()
    notify("Pomodoro", sound_on_end)

def main():
    session = 1
    banner()
    print(f"{YELLOW}{BOLD}  Ihola owo -- Sesion #{session}{RESET}")
    print(f"{CYAN}  Ctrl+C para salir  |  s para saltar\n{RESET}")
    time.sleep(2)

    while True:
        # ESTUDIO
        banner()
        print(f"{PINK}{BOLD}  * Sesion de estudio #{session} *{RESET}\n")
        print(PINK + KITTY_STUDY + RESET)
        countdown(STUDY_MINS, "Estudio", PINK, SOUND_STUDY)

        # DESCANSO
        banner()
        print(f"{GREEN}{BOLD}  * Descanso #{session} *{RESET}\n")
        print(GREEN + KITTY_BREAK + RESET)
        countdown(BREAK_MINS, "Descanso", GREEN, SOUND_BREAK)

        session += 1
        banner()
        print(f"{YELLOW}{BOLD}  Pomodoro completado! #{session}...\n{RESET}")
        time.sleep(3)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}  bye{RESET}\n")
        sys.exit(0)
