
import sys

MOD = 10**9 + 7

def resolver():
    datos = list(map(int, sys.stdin.buffer.read().split()))

    C = datos[0]
    casos = datos[1:]

    max_n = max(casos)

    dp = [0] * (max_n + 2)
    dp[0] = 1

    for n in range(1, max_n + 2):
        for costo in range(2, 12):
            if n >= costo:
                dp[n] = (dp[n] + dp[n - costo]) % MOD

    salida = []

    for n in casos:
        salida.append(str(dp[n + 1]))

    sys.stdout.write("\n".join(salida))



resolver()
