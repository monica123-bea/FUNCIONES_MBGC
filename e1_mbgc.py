# Mónica García
# EJERCICIO 1

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

def greet():
    # Función que muestra el saluco ¡Hola amiga! por pantalla
    print('¡Hola amiga!')
    return

greet()