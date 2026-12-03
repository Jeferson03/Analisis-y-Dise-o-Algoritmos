
import sys


def costo_optimo(f):
    n = len(f)

    if n == 0:
        return 0

    # Sumas prefijas
    pref = [0] * (n + 1)

    for i in range(n):
        pref[i + 1] = pref[i] + f[i]

    # dp[i][j]: costo mínimo del intervalo [i, j]
    dp = [[0] * n for _ in range(n)]

    # Intervalos de longitud creciente
    for longitud in range(1, n + 1):
        for i in range(n - longitud + 1):
            j = i + longitud - 1

            suma = pref[j + 1] - pref[i]

            mejor = float("inf")

            # Probar cada elemento como raíz
            for k in range(i, j + 1):
                izquierdo = dp[i][k - 1] if k > i else 0
                derecho = dp[k + 1][j] if k < j else 0

                costo = izquierdo + derecho

                mejor = min(mejor, costo)

            dp[i][j] = suma + mejor

    return dp[0][n - 1]


def resolver():
    lineas = sys.stdin.read().splitlines()

    C = int(lineas[0])
    salida = []

    for i in range(1, C + 1):
        frecuencias = list(map(int, lineas[i].split()))

        salida.append(str(costo_optimo(frecuencias)))

    sys.stdout.write("\n".join(salida))



resolver()
