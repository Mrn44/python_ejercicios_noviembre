"""Pide el año de nacimiento y determina si es bisiesto. Luego calcula la edad del usuario
y verifica si es mayor de edad (18+) """

from datetime import date


anio_actual = date.today().year
anio_nac = int(input("Ingrese su año de nacimiento: "))

if anio_nac <= 0 or anio_nac > anio_actual:
    print("Año de nacimiento no válido.")
else:
    if (anio_nac % 4 == 0 and anio_nac % 100 != 0) or (anio_nac % 400 == 0):
        print(f"El año {anio_nac} es bisiesto.")
    else:
        print(f"El año {anio_nac} no es bisiesto.")

    edad = anio_actual - anio_nac
    print(f"Edad aproximada: {edad} años.")

    if edad >= 18:
        print("Es mayor de edad.")
    else:
        print("Es menor de edad.")
