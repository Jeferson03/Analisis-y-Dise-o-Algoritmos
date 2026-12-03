import sys

def suma_digitos(n):
    total = 0
    inicio = 1
    cantidad = 1

    while inicio <= n:
        fin = min(n, inicio * 10 - 1)
        total += (fin - inicio + 1) * cantidad

        inicio *= 10
        cantidad += 1

    return total


def buscar_pagina(m):
    total = suma_digitos(m)

    izquierda = 1
    derecha = m
    respuesta = 0

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        suma = suma_digitos(medio)

        if 2 * suma == total:
            return medio

        if 2 * suma < total:
            respuesta = medio
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return respuesta


def resolver():
    datos = list(map(int, sys.stdin.read().split()))
    salida = []

    for m in datos:
        if m == 0:
            break

        salida.append(str(buscar_pagina(m)))

    sys.stdout.write("\n".join(salida))



resolver()

