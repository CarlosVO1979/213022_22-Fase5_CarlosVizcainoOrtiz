
 # ASO 1: DEFINIR LOS DATOS INICIALES
# Matriz: cada fila representa a una persona con sus horas diarias
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ==============================================================

registro_horas = [
    ["Carlos Pérez",   8, 9, 8, 10, 8],
    ["María Gómez",    7, 8, 8,  8, 7],
    ["Juan Rodríguez", 9, 9, 8,  9, 9],
    ["Ana Martínez",   8, 7, 8,  7, 8]
]

# ==============================================================
# PASO 2: DEFINIR LA FUNCIÓN DE ANÁLISIS
# Esta función recibe una lista con las horas de cada día
# y devuelve el total de horas y la clasificación de la jornada
# ==============================================================

def calcular_total_y_clasificacion(horas_por_dia):
    """
    Calcula el total de horas semanales y clasifica la jornada.
    
    Parámetro:
        horas_por_dia -- lista con las horas trabajadas cada día
        
    Retorno:
        tupla con (total_de_horas, clasificacion)
    """
    # Suma todas las horas de lunes a viernes
    total = sum(horas_por_dia)
    
    # Lógica de negocio según las reglas establecidas
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    
    # Devolvemos ambos resultados
    return total, clasificacion

# ==============================================================
# PASO 3: GENERAR EL INFORME FINAL
# Recorremos cada fila de la matriz y mostramos los resultados
# ==============================================================

print("=" * 65)
print("           INFORME DE HORAS TRABAJADAS SEMANALES")
print("=" * 65)
print(f"{'N°':<3} {'Nombre del Recurso':<20} {'Total Horas':<12} {'Clasificación de Jornada'}")
print("-" * 65)

# Contador para numerar cada fila
numero = 1

# Recorremos cada registro en la matriz
for fila in registro_horas:
    # Extraemos los datos de la fila actual
    nombre = fila[0]                  # El primer elemento es el nombre
    horas_diarias = fila[1:]          # Del segundo al sexto son las horas de cada día
    
    # Llamamos a nuestra función para obtener los resultados
    total_horas, tipo_jornada = calcular_total_y_clasificacion(horas_diarias)
    
    # Mostramos los resultados formateados
    print(f"{numero:<3} {nombre:<20} {total_horas:<12} {tipo_jornada}")
    
    # Incrementamos el número para el siguiente registro
    numero = numero + 1

print("=" * 65)
print("Análisis completado con éxito.")
