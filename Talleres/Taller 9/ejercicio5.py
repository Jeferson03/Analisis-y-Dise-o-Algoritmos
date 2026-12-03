
import sys
from bisect import bisect_right

def resolver_caso(rocas):
    torres = []

    for roca in rocas:
        # Buscar la primera cima estrictamente mayor
        pos = bisect_right(torres, roca)

        if pos < len(torres):
            # Reutilizar una torre
            torres[pos] = roca
        else:
            # Necesitamos una torre nueva
            torres.append(roca)

    return len(torres)


def resolver():
    lineas = sys.stdin.read().splitlines()

    C = int(lineas[0])
    salida = []

    for i in range(1, C + 1):
        rocas = list(map(int, lineas[i].split()))
        salida.append(str(resolver_caso(rocas)))

    sys.stdout.write("\n".join(salida))



resolver()
