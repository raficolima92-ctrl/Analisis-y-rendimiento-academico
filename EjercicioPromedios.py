
print("=== ANÁLISIS Y RENDIMIENTO ACADÉMICO ===")

suma = 0
aprobados = 0
reprobados = 0

cantidad = int(input("Ingrese la cantidad de estudiantes: "))
while cantidad <= 0:
    print("Error: la cantidad debe ser mayor que 0.")
    cantidad = int(input("Ingrese la cantidad de estudiantes: "))

for i in range(1, cantidad + 1):
    nota = float(input(f"Ingrese la nota del estudiante {i} : "))

    while nota < 0 or nota > 10:
        print("Error: la nota debe estar entre 0 y 10.")
        nota = float(input(f"Ingrese la nota del estudiante {i} : "))

    suma = suma + nota

    if nota >= 7:
        aprobados = aprobados + 1
    else:
        reprobados = reprobados + 1

promedio = suma / cantidad

print()
print("=== REPORTE DEL CURSO ===")
print(f"Total de estudiantes: {cantidad}")
print(f"Promedio del curso: {promedio:.2f}")
print(f"Aprobados: {aprobados}")
print(f"Reprobados: {reprobados}")
