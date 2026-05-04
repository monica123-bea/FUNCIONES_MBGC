# Mónica García
# EJERCICIO 7

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

def square(sample):
    # Función que calcula los cuadrados de una lista de números.
    # Parámetros
    # sample: Es una lista de números
    # Devuelve una lista con los cuadrados de los números de la lista sample.
    list = []
    for i in sample:
        list.append(i**2)
    return list

print(square([1, 2, 3, 4, 5]))
print(square([2.3, 5.7, 6.8, 9.7, 12.1, 15.6]))