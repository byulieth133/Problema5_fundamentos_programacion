# PROBLEMA 5 - CONTROL DE HORAS TRABAJADAS
# Curso: Fundamentos de Programacion - UNAD
# Estudiante: Erika Yulieth Barrero
# 1. Crear la matriz de recursos

recursos = [
    ["Carlos", 8, 8, 8, 8, 10],
    ["Maria", 8, 8, 8, 8, 8],
    ["Andres", 9, 9, 9, 9, 9],
    ["Laura", 7, 8, 8, 8, 8]
]


# 2. Funcion para calcular y clasificar las horas

def calcular_jornada(recurso):

    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# 3. Mostrar los resultados

print("REPORTE SEMANAL DE HORAS TRABAJADAS")
print("-----------------------------------")

for recurso in recursos:

    total, clasificacion = calcular_jornada(recurso)

    print("Trabajador:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("-----------------------------------")
