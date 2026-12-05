videoteca = [
    ["Star wars", 2009, 8.0, "Ciencia ficcion"],
    ["intensamente", 2021, 8.3, "Animacion"],
    ["Regreso al futuro", 2020, 8.0, "Ciencia ficcion"],
    ["Encanto", 2018, 7.8, "Animacion"],
    ["Spider-Man", 2022, 8.7, "Accion"],
    ["Belleza verdadera", 2024, 8.7, "Drama"],
    ["Barbie", 2023, 8.0, "Comedia"]
]

umbral_calificacion = 8.0
año_limite = 2023

def contar_titulos(matriz, umbral, año):
    """Cuenta los titulos que cumplen ambos criterios."""
    contador = 0
    for titulo in matriz:
        if titulo[2] >= umbral and titulo[1] >= año:
            contador += 1
    return contador

total = contar_titulos(videoteca, umbral_calificacion, año_limite)

print("VIDEOTECA DIGITAL")
print("Calificacion minima:", umbral_calificacion)
print("Año minimo:", año_limite)
print("Total de titulos que cumplen ambos criterios:", total)

