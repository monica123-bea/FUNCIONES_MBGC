# Mónica García
# EJERCICIO 4

from colorama import init, Fore, Back, Style

import pyfiglet

titulo = pyfiglet.figlet_format("MONICA")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
init()
print(Fore.GREEN + "")

def invoice(amount, vat=21):
    # Función de aplica el IVA a una factura
    # Parametros
    # amount: Es la cantidad sin IVA
    # vat: Es el porcentaje de IVA
    # Devuelve el total de la factura una vez aplicado el IVA
    return amount + amount*vat/100
print(invoice(1000,10))
print(invoice(1000))