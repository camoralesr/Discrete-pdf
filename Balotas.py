import random
import pandas as pd


# ============================================================
# EXPERIMENTO ALEATORIO:
# EXTRACCIÓN DE DOS BOLAS CON REEMPLAZO
# ============================================================


# ------------------------------------------------------------
# 1. Función para solicitar cantidades válidas
# ------------------------------------------------------------
def pedir_cantidad(mensaje):
    """
    Solicita un número entero mayor o igual que cero.
    """

    while True:
        try:
            cantidad = int(input(mensaje))

            if cantidad < 0:
                print("La cantidad no puede ser negativa.")
                continue

            return cantidad

        except ValueError:
            print("Debe ingresar un número entero.")


# ------------------------------------------------------------
# 2. Ingreso de la composición de la urna
# ------------------------------------------------------------
print("=" * 70)
print("EXPERIMENTO: DOS EXTRACCIONES CON REEMPLAZO")
print("=" * 70)

n1 = pedir_cantidad("Número de bolas blancas: ")
n2 = pedir_cantidad("Número de bolas rojas: ")
n3 = pedir_cantidad("Número de bolas azules: ")
n4 = pedir_cantidad("Número de bolas amarillas: ")

N = n1 + n2 + n3 + n4

if N == 0:
    print("\nLa urna debe contener al menos una bola.")
    raise SystemExit


# ------------------------------------------------------------
# 3. Colores y cantidades
# ------------------------------------------------------------
cantidades = {
    "Blanca": n1,
    "Roja": n2,
    "Azul": n3,
    "Amarilla": n4
}

colores = list(cantidades.keys())


# ------------------------------------------------------------
# 4. Construcción matricial del espacio muestral
# ------------------------------------------------------------

# Matriz con los resultados ordenados
matriz_espacio_muestral = pd.DataFrame(
    index=colores,
    columns=colores
)

# Matriz con las probabilidades teóricas
matriz_probabilidades = pd.DataFrame(
    index=colores,
    columns=colores,
    dtype=float
)

# Matriz con los porcentajes teóricos
matriz_porcentajes = pd.DataFrame(
    index=colores,
    columns=colores,
    dtype=float
)

for primer_color in colores:

    for segundo_color in colores:

        probabilidad = (
            cantidades[primer_color] / N
        ) * (
            cantidades[segundo_color] / N
        )

        matriz_espacio_muestral.loc[
            primer_color,
            segundo_color
        ] = f"({primer_color}, {segundo_color})"

        matriz_probabilidades.loc[
            primer_color,
            segundo_color
        ] = probabilidad

        matriz_porcentajes.loc[
            primer_color,
            segundo_color
        ] = 100 * probabilidad


# ------------------------------------------------------------
# 5. Mostrar el espacio muestral como matriz
# ------------------------------------------------------------
print("\n" + "=" * 70)
print("ESPACIO MUESTRAL")
print("Filas: primera extracción")
print("Columnas: segunda extracción")
print("=" * 70)

print(matriz_espacio_muestral.to_string())


# ------------------------------------------------------------
# 6. Mostrar la matriz de probabilidades teóricas
# ------------------------------------------------------------
print("\n" + "=" * 70)
print("MATRIZ DE PROBABILIDADES TEÓRICAS")
print("Filas: primera extracción")
print("Columnas: segunda extracción")
print("=" * 70)

print(
    matriz_probabilidades.to_string(
        float_format=lambda x: f"{x:.4f}"
    )
)


# ------------------------------------------------------------
# 7. Mostrar la matriz de porcentajes
# ------------------------------------------------------------
print("\n" + "=" * 70)
print("MATRIZ DE PORCENTAJES TEÓRICOS")
print("=" * 70)

matriz_porcentajes_texto = matriz_porcentajes.map(
    lambda x: f"{x:.2f}%"
)

print(matriz_porcentajes_texto.to_string())


# ------------------------------------------------------------
# 8. Verificación de la suma de probabilidades
# ------------------------------------------------------------
suma_probabilidades = matriz_probabilidades.to_numpy().sum()

print("\nSuma de todas las probabilidades:")
print(f"{suma_probabilidades:.4f}")


# ------------------------------------------------------------
# 9. Probabilidades de algunos eventos
# ------------------------------------------------------------

# Dos bolas del mismo color
prob_mismo_color = (
    (n1 / N) ** 2
    + (n2 / N) ** 2
    + (n3 / N) ** 2
    + (n4 / N) ** 2
)

# Dos bolas de diferente color
prob_diferente_color = 1 - prob_mismo_color

# Al menos una bola blanca
prob_al_menos_una_blanca = 1 - ((N - n1) / N) ** 2

# Exactamente una bola blanca
prob_exactamente_una_blanca = (
    2 * (n1 / N) * ((N - n1) / N)
)

print("\n" + "=" * 70)
print("PROBABILIDADES DE ALGUNOS EVENTOS")
print("=" * 70)

print(
    f"Dos bolas del mismo color: "
    f"{prob_mismo_color:.4f} "
    f"({100 * prob_mismo_color:.2f}%)"
)

print(
    f"Dos bolas de colores diferentes: "
    f"{prob_diferente_color:.4f} "
    f"({100 * prob_diferente_color:.2f}%)"
)

print(
    f"Al menos una bola blanca: "
    f"{prob_al_menos_una_blanca:.4f} "
    f"({100 * prob_al_menos_una_blanca:.2f}%)"
)

print(
    f"Exactamente una bola blanca: "
    f"{prob_exactamente_una_blanca:.4f} "
    f"({100 * prob_exactamente_una_blanca:.2f}%)"
)


# ------------------------------------------------------------
# 10. Simulación del experimento
# ------------------------------------------------------------
numero_experimentos = pedir_cantidad(
    "\n¿Cuántas veces desea simular el experimento?: "
)

if numero_experimentos == 0:
    print("No se realizó la simulación.")
    raise SystemExit


# Crear la urna
urna = (
    ["Blanca"] * n1
    + ["Roja"] * n2
    + ["Azul"] * n3
    + ["Amarilla"] * n4
)


# Matriz de frecuencias experimentales
matriz_frecuencias = pd.DataFrame(
    0,
    index=colores,
    columns=colores,
    dtype=int
)


# Realizar las simulaciones
for _ in range(numero_experimentos):

    # Al haber reemplazo, las dos elecciones se realizan
    # sobre la urna completa.
    primera_bola = random.choice(urna)
    segunda_bola = random.choice(urna)

    matriz_frecuencias.loc[
        primera_bola,
        segunda_bola
    ] += 1


# ------------------------------------------------------------
# 11. Matriz de probabilidades experimentales
# ------------------------------------------------------------
matriz_probabilidades_experimentales = (
    matriz_frecuencias / numero_experimentos
)


# ------------------------------------------------------------
# 12. Mostrar frecuencias experimentales
# ------------------------------------------------------------
print("\n" + "=" * 70)
print("MATRIZ DE FRECUENCIAS EXPERIMENTALES")
print("Filas: primera extracción")
print("Columnas: segunda extracción")
print("=" * 70)

print(matriz_frecuencias.to_string())


# ------------------------------------------------------------
# 13. Mostrar probabilidades experimentales
# ------------------------------------------------------------
print("\n" + "=" * 70)
print("MATRIZ DE PROBABILIDADES EXPERIMENTALES")
print("=" * 70)

print(
    matriz_probabilidades_experimentales.to_string(
        float_format=lambda x: f"{x:.4f}"
    )
)


# ------------------------------------------------------------
# 14. Comparación teórica y experimental
# ------------------------------------------------------------
matriz_comparacion = pd.DataFrame(
    index=colores,
    columns=colores
)

for primer_color in colores:

    for segundo_color in colores:

        teorica = matriz_probabilidades.loc[
            primer_color,
            segundo_color
        ]

        experimental = matriz_probabilidades_experimentales.loc[
            primer_color,
            segundo_color
        ]

        matriz_comparacion.loc[
            primer_color,
            segundo_color
        ] = (
            f"T:{teorica:.4f} | "
            f"E:{experimental:.4f}"
        )


print("\n" + "=" * 70)
print("COMPARACIÓN ENTRE PROBABILIDAD TEÓRICA Y EXPERIMENTAL")
print("T = probabilidad teórica")
print("E = probabilidad experimental")
print("=" * 70)

print(matriz_comparacion.to_string())


# ------------------------------------------------------------
# 15. Matriz del error absoluto
# ------------------------------------------------------------
matriz_error = abs(
    matriz_probabilidades
    - matriz_probabilidades_experimentales
)

print("\n" + "=" * 70)
print("MATRIZ DEL ERROR ABSOLUTO")
print("|Probabilidad teórica - Probabilidad experimental|")
print("=" * 70)

print(
    matriz_error.to_string(
        float_format=lambda x: f"{x:.4f}"
    )
)