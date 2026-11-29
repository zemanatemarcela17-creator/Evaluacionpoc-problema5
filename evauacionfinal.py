# R1 - Matriz de recursos y horas
# Nombre, Lun, Mar, Mie, Jue, Vie
datos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Maria", 7, 8, 7, 8, 7],
    ["Carlos", 10, 10, 8, 8, 10]
]

# R2 - Modulo / Funcion calcular_jornada
def calcular_jornada(horas):
    total = sum(horas)
    return total

# R3 y R4 - Clasificar y mostrar
for persona in datos:
    nombre = persona[0]
    horas = persona[1:]
    
    # R2 - Llamamos a la funcion
    total = calcular_jornada(horas)
    
    # R3 - Clasificacion
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"
    
    # R4 - Mostrar resultado
    print(nombre, total, clasificacion)