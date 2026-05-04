# Mónica García
# EJERCICIO 5

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

def circle_area(radius):
    # Función que calcula el area de un circulo
    # Parametros
    # radius: Es el radio del círculo
    # Devuelve el area del circulo de racio radius
    pi = 3.1415
    return pi*radius**2

def cilinder_volume(radius, high):
    # Funcion que calcula el volumen de un cilindro
    # parametros
    # radius: es el radio de la base del cilindro
    # high: es la altura del cilindro
    # Devulve el volumen del cilindro de racio radius y altura high
    return circle_area(radius)*high

print(cilinder_volume(3,5))

