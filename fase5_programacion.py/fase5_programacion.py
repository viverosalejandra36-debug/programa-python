# ==========================================
# FASE 5 - FUNDAMENTOS DE PROGRAMACIÓN
# Problema 5
# María Alejandra Viveros Ordoñez
# ==========================================

# Matriz con recursos y horas trabajadas
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Carlos", 8, 9, 8, 10, 9],
    ["Ana", 7, 8, 8, 7, 8],
    ["Luis", 10, 9, 10, 9, 10],
    ["María", 8, 8, 8, 8, 8]
]

# Función para calcular horas y clasificar jornada
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Título
print("======================================")
print("REPORTE DE HORAS TRABAJADAS")
print("======================================")

# Recorrer matriz
for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total_horas, jornada = calcular_jornada(horas)

    print(f"\nRecurso: {nombre}")
    print(f"Total de horas: {total_horas}")
    print(f"Clasificación: {jornada}")

print("\n======================================")
print("FIN DEL REPORTE")
print("======================================")