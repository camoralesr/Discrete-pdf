import math
import pandas as pd

# ============================================================
# MODELO DE POISSON PARA PREDECIR UN PARTIDO DE FÚTBOL
# ============================================================


# ------------------------------------------------------------
# 1. Función para solicitar números válidos
# ------------------------------------------------------------
def pedir_numero(mensaje, tipo=float, minimo=0):
    """
    Solicita un valor numérico al usuario y verifica que sea válido.
    """

    while True:
        try:
            valor = tipo(input(mensaje))

            if valor < minimo:
                print(f"El valor debe ser mayor o igual que {minimo}.")
                continue

            return valor

        except ValueError:
            print("Entrada no válida. Intente nuevamente.")


# ------------------------------------------------------------
# 2. Función de probabilidad de Poisson
# ------------------------------------------------------------
def poisson(k, lambda_):
    """
    Calcula la probabilidad de marcar exactamente k goles
    para una distribución de Poisson con media lambda_.
    """

    return math.exp(-lambda_) * lambda_**k / math.factorial(k)


# ------------------------------------------------------------
# 3. Solicitud de los nombres de los equipos
# ------------------------------------------------------------
print("=" * 70)
print("MODELO DE POISSON PARA PREDECIR UN PARTIDO DE FÚTBOL")
print("=" * 70)

equipo_1 = input("\nNombre del primer equipo: ").strip().title()
equipo_2 = input("Nombre del segundo equipo: ").strip().title()


# ------------------------------------------------------------
# 4. Datos históricos del primer equipo
# ------------------------------------------------------------
print("\n" + "=" * 70)
print(f"DATOS HISTÓRICOS DE {equipo_1.upper()}")
print("=" * 70)

partidos_1 = pedir_numero(
    f"Partidos jugados por {equipo_1}: ",
    tipo=int,
    minimo=1
)

goles_anotados_1 = pedir_numero(
    f"Goles anotados por {equipo_1}: ",
    tipo=int
)

goles_recibidos_1 = pedir_numero(
    f"Goles recibidos por {equipo_1}: ",
    tipo=int
)


# ------------------------------------------------------------
# 5. Datos históricos del segundo equipo
# ------------------------------------------------------------
print("\n" + "=" * 70)
print(f"DATOS HISTÓRICOS DE {equipo_2.upper()}")
print("=" * 70)

partidos_2 = pedir_numero(
    f"Partidos jugados por {equipo_2}: ",
    tipo=int,
    minimo=1
)

goles_anotados_2 = pedir_numero(
    f"Goles anotados por {equipo_2}: ",
    tipo=int
)

goles_recibidos_2 = pedir_numero(
    f"Goles recibidos por {equipo_2}: ",
    tipo=int
)


# ------------------------------------------------------------
# 6. Máximo de goles para el espacio muestral
# ------------------------------------------------------------
max_goles = pedir_numero(
    "\nMáximo número de goles por equipo en la tabla: ",
    tipo=int,
    minimo=1
)


# ------------------------------------------------------------
# 7. Promedios históricos
# ------------------------------------------------------------
prom_anotados_1 = goles_anotados_1 / partidos_1
prom_recibidos_1 = goles_recibidos_1 / partidos_1

prom_anotados_2 = goles_anotados_2 / partidos_2
prom_recibidos_2 = goles_recibidos_2 / partidos_2


# ------------------------------------------------------------
# 8. Cálculo de los goles esperados
# ------------------------------------------------------------
# Se combina el promedio ofensivo de cada equipo
# con el promedio defensivo de su rival.

lambda_1 = (prom_anotados_1 + prom_recibidos_2) / 2
lambda_2 = (prom_anotados_2 + prom_recibidos_1) / 2


# ------------------------------------------------------------
# 9. Resumen de los parámetros
# ------------------------------------------------------------
print("\n")
print("=" * 70)
print("RESUMEN DE LOS PARÁMETROS HISTÓRICOS")
print("=" * 70)

resumen = pd.DataFrame(
    {
        "Equipo": [equipo_1, equipo_2],
        "Partidos": [partidos_1, partidos_2],
        "Goles anotados": [goles_anotados_1, goles_anotados_2],
        "Goles recibidos": [goles_recibidos_1, goles_recibidos_2],
        "Promedio anotados": [prom_anotados_1, prom_anotados_2],
        "Promedio recibidos": [prom_recibidos_1, prom_recibidos_2],
        "Goles esperados": [lambda_1, lambda_2]
    }
)

print(
    resumen.to_string(
        index=False,
        formatters={
            "Promedio anotados": "{:.3f}".format,
            "Promedio recibidos": "{:.3f}".format,
            "Goles esperados": "{:.3f}".format
        }
    )
)


# ------------------------------------------------------------
# 10. Probabilidades individuales de goles
# ------------------------------------------------------------
prob_1 = [
    poisson(k, lambda_1)
    for k in range(max_goles + 1)
]

prob_2 = [
    poisson(k, lambda_2)
    for k in range(max_goles + 1)
]

print(f"\nProbabilidades individuales de {equipo_1}")

for goles, probabilidad in enumerate(prob_1):
    print(f"{goles} goles: {100 * probabilidad:.2f}%")

print(f"\nProbabilidades individuales de {equipo_2}")

for goles, probabilidad in enumerate(prob_2):
    print(f"{goles} goles: {100 * probabilidad:.2f}%")


# ------------------------------------------------------------
# 11. Matriz de probabilidades de los marcadores
# ------------------------------------------------------------
# Las filas representan los goles del primer equipo.
# Las columnas representan los goles del segundo equipo.

matriz = []

for goles_1 in range(max_goles + 1):

    fila = []

    for goles_2 in range(max_goles + 1):

        prob_marcador = prob_1[goles_1] * prob_2[goles_2]
        fila.append(prob_marcador)

    matriz.append(fila)


# ------------------------------------------------------------
# 12. Tabla no normalizada
# ------------------------------------------------------------
tabla_no_normalizada = pd.DataFrame(
    matriz,
    index=[
        f"{equipo_1} {i}"
        for i in range(max_goles + 1)
    ],
    columns=[
        f"{equipo_2} {j}"
        for j in range(max_goles + 1)
    ]
)

print("\n")
print("=" * 70)
print("TABLA DE PROBABILIDADES NO NORMALIZADA (%)")
print("=" * 70)

print((tabla_no_normalizada * 100).round(3))


# ------------------------------------------------------------
# 13. Probabilidad contenida en el espacio muestral
# ------------------------------------------------------------
probabilidad_espacio = sum(
    sum(fila)
    for fila in matriz
)

print(
    "\nProbabilidad total contenida en los marcadores "
    f"de 0 a {max_goles}: "
    f"{100 * probabilidad_espacio:.2f}%"
)


# ------------------------------------------------------------
# 14. Normalización de la matriz
# ------------------------------------------------------------
matriz_normalizada = [
    [
        probabilidad / probabilidad_espacio
        for probabilidad in fila
    ]
    for fila in matriz
]


# ------------------------------------------------------------
# 15. Tabla normalizada
# ------------------------------------------------------------
tabla_normalizada = pd.DataFrame(
    matriz_normalizada,
    index=[
        f"{equipo_1} {i}"
        for i in range(max_goles + 1)
    ],
    columns=[
        f"{equipo_2} {j}"
        for j in range(max_goles + 1)
    ]
)

print("\n")
print("=" * 70)
print("TABLA NORMALIZADA DE PROBABILIDADES (%)")
print("=" * 70)

print((tabla_normalizada * 100).round(2))


# ------------------------------------------------------------
# 16. Probabilidad de victoria, empate y derrota
# ------------------------------------------------------------
prob_gana_1 = 0
prob_empate = 0
prob_gana_2 = 0

for goles_1 in range(max_goles + 1):

    for goles_2 in range(max_goles + 1):

        probabilidad = matriz_normalizada[goles_1][goles_2]

        if goles_1 > goles_2:
            prob_gana_1 += probabilidad

        elif goles_1 == goles_2:
            prob_empate += probabilidad

        else:
            prob_gana_2 += probabilidad


print("\n")
print("=" * 70)
print("PROBABILIDADES DEL RESULTADO EN 90 MINUTOS")
print("=" * 70)

print(f"Gana {equipo_1}: {100 * prob_gana_1:.2f}%")
print(f"Empate: {100 * prob_empate:.2f}%")
print(f"Gana {equipo_2}: {100 * prob_gana_2:.2f}%")

# ------------------------------------------------------------
# 16.1 Probabilidad de que ambos equipos marquen
# ------------------------------------------------------------
prob_ambos_marcan = 0
prob_no_ambos_marcan = 0

for goles_1 in range(max_goles + 1):

    for goles_2 in range(max_goles + 1):

        probabilidad = matriz_normalizada[goles_1][goles_2]

        # Ambos anotan al menos un gol
        if goles_1 > 0 and goles_2 > 0:
            prob_ambos_marcan += probabilidad

        # Alguno termina con cero goles
        else:
            prob_no_ambos_marcan += probabilidad


print("\n")
print("=" * 70)
print("AMBOS EQUIPOS MARCAN")
print("=" * 70)

print(f"Sí: {100*prob_ambos_marcan:.2f}%")
print(f"No: {100*prob_no_ambos_marcan:.2f}%")

# ------------------------------------------------------------
# 17. Marcador más probable
# ------------------------------------------------------------
marcador_mas_probable = None
mayor_probabilidad = -1

for goles_1 in range(max_goles + 1):

    for goles_2 in range(max_goles + 1):

        probabilidad = matriz_normalizada[goles_1][goles_2]

        if probabilidad > mayor_probabilidad:

            mayor_probabilidad = probabilidad
            marcador_mas_probable = (goles_1, goles_2)


print("\n")
print("=" * 70)
print("MARCADOR MÁS PROBABLE")
print("=" * 70)

print(
    f"{equipo_1} {marcador_mas_probable[0]} - "
    f"{marcador_mas_probable[1]} {equipo_2}"
)

print(
    f"Probabilidad normalizada: "
    f"{100 * mayor_probabilidad:.2f}%"
)


# ------------------------------------------------------------
# 18. Tabla ordenada de los marcadores más probables
# ------------------------------------------------------------
resultados = []

for goles_1 in range(max_goles + 1):

    for goles_2 in range(max_goles + 1):

        resultados.append(
            {
                "Marcador": (
                    f"{equipo_1} {goles_1} - "
                    f"{goles_2} {equipo_2}"
                ),
                "Probabilidad (%)": (
                    100 * matriz_normalizada[goles_1][goles_2]
                )
            }
        )

tabla_resultados = pd.DataFrame(resultados)

tabla_resultados = tabla_resultados.sort_values(
    by="Probabilidad (%)",
    ascending=False
).reset_index(drop=True)

print("\n")
print("=" * 70)
print("MARCADORES ORDENADOS DE MAYOR A MENOR PROBABILIDAD")
print("=" * 70)

print(
    tabla_resultados.to_string(
        index=False,
        formatters={
            "Probabilidad (%)": "{:.2f}".format
        }
    )
)