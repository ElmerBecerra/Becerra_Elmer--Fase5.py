"""
================================================================================
UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Programa: Ingeniería en Inteligencia Artificial y Ciencias de Datos
Curso: Fundamentos de Programación (Código: 213022)
Evaluación Final POA - Fase 5 (Problema 5: Control de Horas y Sobretiempo)

Estudiante: Elmer Eduardo Becerra Rincón
Grupo: 213022_940
Tutor: DIOMAR ANTONIO PINEDA CERVANTES
Fecha: Diciembre de 2026
================================================================================
"""

recursos_trabajadores = ["Ruben", "Andrés", "Jessica", "Elmer"]
matriz=[]
def calcular_horas(fila):
    total_horas = sum(fila[1:])
    if total_horas > 40:
        ordinarias = 40
        extras = total_horas - 40
        clasificacion = "Sobretiempo"
    else:
        ordinarias = total_horas
        extras = 0
        clasificacion = "Horario estándar"
    return total_horas, ordinarias, extras, clasificacion

nuevo_trabajador = input("\nEn la base de datos hay 4 trabajadores ¿Desea agregar un trabajador adicional?: S/N \n").lower()
while nuevo_trabajador not in ["s", "si", "sí", "n", "no"]:
    nuevo_trabajador = input("\nOpción no válida. Por favor responda S o N: \n").lower()
while nuevo_trabajador in ["s", "si", "sí"]:
    nombre_nuevo_trabajador=input("\nPor favor agregue el nombre del nuevo trabajador: \n").capitalize()
    if (
    nombre_nuevo_trabajador in recursos_trabajadores
    or not nombre_nuevo_trabajador.replace(" ", "").isalpha()
    or len(nombre_nuevo_trabajador) < 3
):
        print("\nEl nombre ya ha sido agregado o no es correcto. Por favor revise y corrija\n")
    else:
        recursos_trabajadores.append(nombre_nuevo_trabajador)
    nuevo_trabajador=input("\n¿Desea agregar un nuevo trabajador? S/N: \n").lower()
    while nuevo_trabajador not in ["s", "si", "sí", "n", "no"]:
        nuevo_trabajador = input("\nOpción no válida. Por favor responda S o N: \n").lower()
recursos_dias = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes")

for trabajador in recursos_trabajadores:
    fila = [trabajador]
    horas_semanales = 0
    for dia in recursos_dias:
        max_dia = min(10, 50 - horas_semanales)
        while True:
            try:
                horas = float(input(f"\nIngrese la cantidad de horas trabajadas por {trabajador} el {dia}: \n"))
                if 0 <= horas <= max_dia:
                    break
                else:
                    print(f"\nError: Para este día puede registrar máximo {max_dia} horas o el numero debe ser positivo (tope de 8 horas diarias 2 extras y 40 a la semana maximo 10 extras semanales).\n")
            except ValueError:
                print("\nError: Debe ingresar un valor numerico valido, no se permiten letras, por favor.\n")
        fila.append(horas)
        horas_semanales += horas
    matriz.append(fila)
print("\nMatriz registrada:", matriz)
print("\n--- REPORTE SEMANAL DE HORAS ---")
for fila in matriz:
    nombre = fila[0]
    total, ordinarias, extras, clasificacion = calcular_horas(fila)
    print(f"\nRecurso: {nombre} | Total horas: {total} h | Clasificación: {clasificacion} (Ordinarias: {ordinarias} h, Extras: {extras} h)")
print("\nGracias por contar con nuestro servicio, le esperamos de nuevo.")