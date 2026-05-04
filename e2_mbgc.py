# Mónica García
# EJERCICIO 2

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

def greet(nombre):
    # Función que muestra un saludo por pantalla
    # Parámetros
    # nombre: nombre del usuario
    # Devulve el saludo ¡Hola nombre!
    print('¡Hola ' + nombre + '!')
    return
greet('Alf')
greet('Python')