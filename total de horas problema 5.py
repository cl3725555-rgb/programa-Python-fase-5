# Evaluacion Final roberto carlos londoño mejia  - Problema 5: Total de horas semanales y clasificacion de jornada

LIMITE_HORAS = 40


def procesar_jornada(matriz_horas):
    """Calcula el total de horas de lunes a viernes y clasifica cada recurso."""
    reporte = []

    for recurso in matriz_horas:
        nombre = recurso[0]
        # Sumamos las horas de lunes (indice 1) a viernes (indice 5)
        total_horas = 0
        for dia in range(1, len(recurso)):
            total_horas += recurso[dia]

        if total_horas > LIMITE_HORAS:
            estado = "Sobretiempo"
        else:
            estado = "Horario estándar"

        reporte.append([nombre, total_horas, estado])

    return reporte


def mostrar_resultados(reporte):
    print("\n=== RESUMEN DE HORAS SEMANALES ===")
    for fila in reporte:
        nombre = fila[0]
        total = fila[1]
        estado = fila[2]
        print(f"Recurso: {nombre} | Total horas: {total} | Clasificación: {estado}")


def main():
    # Formato: [Nombre del recurso, Lunes, Martes, Miercoles, Jueves, Viernes]
    horas_semanales = [
        ["Carlos", 8, 9, 8, 8, 9],      # Total: 42 -> Sobretiempo
        ["Laura", 8, 8, 8, 8, 8],       # Total: 40 -> Horario estándar
        ["Diego", 7, 8, 7.5, 8, 7],     # Total: 37.5 -> Horario estándar
        ["Paola", 9, 8, 9, 8.5, 8],     # Total: 42.5 -> Sobretiempo
    ]

    resultados = procesar_jornada(horas_semanales)
    mostrar_resultados(resultados)


if __name__ == "__main__":
    main()
