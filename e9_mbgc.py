# Mónica García
# EJERCICIO 9

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

def mcd(n, m):
    # Función que calcula el máximo común divisor de dos números.
    # Parámetros:
    # - n: Es un número entero.
    # - m: Es un número entero.
    # Devuelve:
    # El máximo común divisor de n y m.
    rest = 0
    while(m > 0):
        rest = m
        m = n % m
        n = rest
    return n

def mcm(n, m):
    # Función que calcula el mínimo común múltiplo de dos números.
    # Parámetros:
    # - n: Es un número entero.
    # - m: Es un número entero.
    # Devuelve:
    # El mínimo común múltiplo de n y m.
    if n > m:
        greater = n
    else:
        greater = m
    while (greater % n != 0) or (greater % m != 0):
        greater += 1
    return greater

print(mcd(24,36))
print(mcm(24,36))