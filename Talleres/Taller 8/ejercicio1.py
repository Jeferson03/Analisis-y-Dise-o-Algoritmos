
import sys
from math import isqrt


def contar_divisores(n):
    cantidad = 0

    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            cantidad += 1

            if i != n // i:
                cantidad += 1

    return cantidad


def fusionar(a, b):
    suma = a + b
    return suma + contar_divisores(suma)


def resolver():
    datos = iter(map(int, sys.stdin.buffer.read().split()))
    C = next(datos)

    salida = []

    for _ in range(C):
        N = next(datos)

        cartas = []
        for _ in range(N):
            identificador = next(datos)
            poder = next(datos)
            cartas.append((identificador, poder))

        # Ordenar las cartas por identificador
        cartas.sort()

        poderes = [poder for _, poder in cartas]

        # DP por intervalos
        dp = [[0] * N for _ in range(N)]

        for i in range(N):
            dp[i][i] = poderes[i]

        for longitud in range(2, N + 1):
            for i in range(N - longitud + 1):
                j = i + longitud - 1

                mejor = 0

                for k in range(i, j):
                    resultado = fusionar(
                        dp[i][k],
                        dp[k + 1][j]
                    )

                    mejor = max(mejor, resultado)

                dp[i][j] = mejor

        salida.append(str(dp[0][N - 1]))

    sys.stdout.write("\n".join(salida))



resolver()
