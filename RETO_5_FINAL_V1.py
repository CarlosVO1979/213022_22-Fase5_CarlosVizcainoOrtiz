# ==========================================
# Estudiante: Carlos Roberto Vizcaino Ortiz
# Programa: Ingenieria Electronica
# Codigo: Propia Autoria
# ==========================================


# ==========================================
# Problema 5: Horas trabajadas por equipo
# ==========================================

# ----------------------
# Datos iniciales: Matriz con 4 recursos
# Formato: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ----------------------
horas_trabajadas = [
    ["Carlos", 8, 9, 8, 10, 8],
    ["María", 7, 8, 8, 8, 7],
    ["Juan", 9, 9, 8, 9, 9],
    ["Ana", 8, 7, 8, 7, 8]
]

# ----------------------
# Módulo: Función para calcular total y clasificar jornada
  # ----------------------
def analizar_jornada(horas_diarias):
    total = sum(horas_diarias)  # Suma las horas de lunes a viernes
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion

# ----------------------
# Salida: Informe completo
# ----------------------
print("=" * 55)
print("          INFORME DE HORAS SEMANALES")
print("=" * 55)
print(f"{'Recurso':<12} {'Total Horas':<12} {'Clasificación':<20}")
print("-" * 55)

for registro in horas_trabajadas:
    nombre = registro[0]
    horas_semana = registro[1:]  # Extrae solo las horas de cada día
    total_horas, tipo_jornada = analizar_jornada(horas_semana)
    print(f"{nombre:<12} {total_horas:<12} {tipo_jornada:<20}")

print("=" * 55)