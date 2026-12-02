# Problema 5: horas trabajadas por un equipo durante la semana.
# Cada fila contiene: nombre, lunes, martes, miercoles, jueves y viernes.

horas_equipo = [
    ["Ana Torres", 9, 9, 9, 9, 9],
    ["Luis Ramirez", 8, 8, 8, 8, 8],
    ["Marta Ruiz", 7, 7, 7, 7, 7],
    ["Carlos Vega", 8, 8, 8, 7, 7]
]


def calcular_jornada(fila_recurso):
    """Suma las horas de lunes a viernes y clasifica la jornada."""
    total_horas = 0

    for dia in range(1, 6):
        total_horas = total_horas + fila_recurso[dia]

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def imprimir_reporte(matriz_recursos):
    """Recorre la matriz e imprime el total y la clasificación."""
    print("REPORTE DE HORAS SEMANALES")
    print("-" * 68)
    print("{:<22} {:>18} {:>24}".format(
        "Recurso", "Total de horas", "Clasificación"
    ))
    print("-" * 68)

    for fila_recurso in matriz_recursos:
        total_horas, clasificacion = calcular_jornada(fila_recurso)
        print("{:<22} {:>18} {:>24}".format(
            fila_recurso[0], total_horas, clasificacion
        ))

    print("-" * 68)


imprimir_reporte(horas_equipo)
