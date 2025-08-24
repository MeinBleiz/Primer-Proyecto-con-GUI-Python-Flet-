import random


def generador_de_claves(longitud):
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%*().,;:_- +-"
    # input_longitud = int(input("Ingrese la longitud de la clave: "))
    if 8 <= longitud <= 50:
        clave = ""
        for i in range(longitud):
            clave += random.choice(caracteres)
        return clave
    elif 20 <= longitud:
        return "La Longitud debe ser Menor de 50"
    else:
        return "La Longitud debe ser Mayor de 8"


# print("Clave generada:", generador_de_claves(12))
