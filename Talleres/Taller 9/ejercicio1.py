
import sys

def merge_sort(arr, salida):
    # Caso base: un solo elemento también se imprime
    if len(arr) == 1:
        salida.append(arr[0])
        return arr

    medio = len(arr) // 2

    izquierda = merge_sort(arr[:medio], salida)
    derecha = merge_sort(arr[medio:], salida)

    combinado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            combinado.append(izquierda[i])
            i += 1
        else:
            combinado.append(derecha[j])
            j += 1

    combinado.extend(izquierda[i:])
    combinado.extend(derecha[j:])

    salida.append("".join(combinado))

    return combinado


def resolver():
    lineas = sys.stdin.read().splitlines()

    C = int(lineas[0])
    resultados = []

    for caso in range(1, C + 1):
        arr = lineas[caso].split()
        salida = []

        merge_sort(arr, salida)

        resultados.append(
            f"caso {caso}:\n" + "\n".join(salida)
        )

    sys.stdout.write("\n\n".join(resultados))



resolver()

