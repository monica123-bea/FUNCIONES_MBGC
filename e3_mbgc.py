# Mónica García
# EJERCICIO 3

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

def factorial(n):
    # Función que calcula el factorial de un número entero positivo.
    # Parámetros
    # n: Es un entero positivo.
    # Devuelve el factorial de n.
    tmp = 1
    for i in range(n):
        tmp *= i + 1
    return tmp


print(factorial(4))
print(factorial(20))