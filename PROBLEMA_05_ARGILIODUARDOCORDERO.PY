
# PROBLEMA 5 - CALCULO DE HORAS SEMANALES

# Matriz con los datos de los trabajadores y las horas
# laboradas de lunes a viernes.

trabajadores = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 8, 9, 8, 8],
    ["Marta", 7, 8, 8, 7, 8],
    ["Carlos", 9, 9, 9, 9, 9]
]


# Funcion para calcular las horas y clasificar la jornada
def calcular_jornada(trabajador):
    total_horas = sum(trabajador[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar los resultados
print("==============================================")
print("          REPORTE DE HORAS SEMANALES")
print("==============================================")
print("Nombre       Total de horas   Clasificacion")
print("----------------------------------------------")

# Recorrer la matriz y procesar cada trabajador
for trabajador in trabajadores:
    total, clasificacion = calcular_jornada(trabajador)

    print(f"{trabajador[0]:<13} {total:<16} {clasificacion}")

print("----------------------------------------------")
print("Proceso finalizado correctamente.")

