
import sys


def multiplicar_matrices(p):
    n = len(p) - 1

    dp = [[0] * (n + 1) for _ in range(n + 1)]
    split = [[0] * (n + 1) for _ in range(n + 1)]

    for longitud in range(2, n + 1):
        for i in range(1, n - longitud + 2):
            j = i + longitud - 1

            mejor = float("inf")

            for k in range(i, j):
                costo = (
                    dp[i][k]
                    + dp[k + 1][j]
                    + p[i - 1] * p[k] * p[j]
                )

                if costo < mejor:
                    mejor = costo
                    split[i][j] = k

            dp[i][j] = mejor

    def construir(i, j):
        if i == j:
            return f"M{i}"

        k = split[i][j]

        izquierda = construir(i, k)
        derecha = construir(k + 1, j)

        return f"({izquierda} x {derecha})"

    return construir(1, n)


def resolver():
    lineas = sys.stdin.read().strip().splitlines()

    C = int(lineas[0])
    salida = []

    for i in range(1, C + 1):
        p = list(map(int, lineas[i].split()))
        salida.append(multiplicar_matrices(p))

    sys.stdout.write("\n".join(salida))



resolver()
