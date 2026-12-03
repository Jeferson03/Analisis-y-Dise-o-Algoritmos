
import sys

def multiplicar(x, y, n, salida):
    # Caso base: números de un solo dígito
    if n == 1:
        resultado = int(x) * int(y)
        salida.append(str(resultado))
        return resultado

    medio = n // 2

    # Dividir ambos números en dos mitades
    a = x[:medio]
    b = x[medio:]

    c = y[:medio]
    d = y[medio:]

    # Calcular los cuatro subproductos recursivamente
    p1 = multiplicar(a, c, medio, salida)
    p2 = multiplicar(a, d, medio, salida)
    p3 = multiplicar(b, c, medio, salida)
    p4 = multiplicar(b, d, medio, salida)

    # Combinar los cuatro resultados
    resultado = (
        p1 * (10 ** n)
        + (p2 + p3) * (10 ** medio)
        + p4
    )

    # Imprimir el resultado de esta multiplicación
    salida.append(str(resultado))

    return resultado


def resolver():
    datos = sys.stdin.read().split()

    C = int(datos[0])
    pos = 1

    resultados = []

    for caso in range(1, C + 1):
        n = int(datos[pos])
        x = datos[pos + 1]
        y = datos[pos + 2]
        pos += 3

        salida = []

        multiplicar(x, y, n, salida)

        resultados.append(
            f"caso {caso}:\n" + "\n".join(salida)
        )

    sys.stdout.write("\n\n".join(resultados))



resolver()
