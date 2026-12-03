
import sys

def resolver():
    datos = sys.stdin.read().split()
    pos = 0

    M = int(datos[pos])
    pos += 1

    resultados = []

    for maraton in range(1, M + 1):
        R = int(datos[pos])
        pos += 1

        # Matrices para los 1000 equipos y 12 problemas
        incorrectos = [[0] * 13 for _ in range(1001)]
        resueltos = [[False] * 13 for _ in range(1001)]

        # [problemas resueltos, penalizacion]
        puntuaciones = [[0, 0] for _ in range(1001)]

        for _ in range(R):
            equipo = int(datos[pos])
            problema = int(datos[pos + 1])
            tiempo = int(datos[pos + 2])
            resultado = datos[pos + 3]
            pos += 4

            # Ignorar envios de problemas ya resueltos
            if resueltos[equipo][problema]:
                continue

            if resultado == "I":
                incorrectos[equipo][problema] += 1

            elif resultado == "C":
                resueltos[equipo][problema] = True

                puntuaciones[equipo][0] += 1

                penalizacion = (
                    tiempo + 20 * incorrectos[equipo][problema]
                )

                puntuaciones[equipo][1] += penalizacion

        # Construir la tabla de clasificacion
        tabla = []

        for equipo in range(1, 1001):
            problemas, penalizacion = puntuaciones[equipo]

            if problemas > 0:
                tabla.append((equipo, problemas, penalizacion))

        # Ordenar segun las reglas de la maraton
        tabla.sort(key=lambda x: (-x[1], x[2], x[0]))

        # Construir la salida
        salida = [f"maraton {maraton}:"]

        for equipo, problemas, penalizacion in tabla:
            salida.append(f"{equipo} {problemas} {penalizacion}")

        resultados.append("\n".join(salida))

    sys.stdout.write("\n\n".join(resultados))



resolver()
