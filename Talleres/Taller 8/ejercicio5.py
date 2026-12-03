
import sys


def arbol_optimo(bombillas):
    n = len(bombillas)

    if n == 0:
        return []

    # Sumas prefijas de los lumenes
    pref = [0] * (n + 1)

    for i in range(n):
        pref[i + 1] = pref[i] + bombillas[i][1]

    # dp[i][j]: costo minimo del intervalo
    dp = [[0] * n for _ in range(n)]

    # raiz[i][j]: indice de la raiz optima
    raiz = [[0] * n for _ in range(n)]

    # DP por intervalos
    for longitud in range(1, n + 1):
        for i in range(n - longitud + 1):
            j = i + longitud - 1

            suma = pref[j + 1] - pref[i]
            mejor = float("inf")

            for k in range(i, j + 1):
                izquierdo = dp[i][k - 1] if k > i else 0
                derecho = dp[k + 1][j] if k < j else 0

                costo = izquierdo + derecho

                if costo < mejor:
                    mejor = costo
                    raiz[i][j] = k

            dp[i][j] = suma + mejor

    # Recorrido derecha - raiz - izquierda
    dibujo = []

    def dibujar(i, j, nivel):
        if i > j:
            return

        k = raiz[i][j]

        # Subarbol derecho
        dibujar(k + 1, j, nivel + 1)

        # Nodo actual
        serial = bombillas[k][0]
        dibujo.append("\t" * nivel + serial)

        # Subarbol izquierdo
        dibujar(i, k - 1, nivel + 1)

    dibujar(0, n - 1, 0)

    return dibujo


def resolver():
    lineas = sys.stdin.read().splitlines()

    C = int(lineas[0].strip())
    salida = []

    for caso in range(1, C + 1):
        datos = lineas[caso].split()

        bombillas = []

        for dato in datos:
            serial, lumenes = dato.split(":")
            bombillas.append((serial, int(lumenes)))

        # Ordenar por serial
        bombillas.sort(key=lambda x: x[0])

        dibujo = arbol_optimo(bombillas)

        bloque = f"caso {caso}:\n\n"
        bloque += "\n".join(dibujo)

        salida.append(bloque)

    sys.stdout.write("\n\n".join(salida))



resolver()
