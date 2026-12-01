# ==============================================================
# Alumno: Carlos Roberto Vizcaino Ortiz
# Programa: Ingenieria Electronica UNAD - ZCAR
# Codigo: Propia Autoria
# ==============================================================

# ==============================================================
# Nombre del programa: Control de Horarios y Cálculo de Horas Semanales
# Descripción: Este programa permite registrar el turno, hora de entrada
#              y salida de cada trabajador. Calcula las horas diarias y
#              totales semanales, y clasifica la jornada según el turno.
# ==============================================================

# ==============================================================
# FUNCIÓN: Determinar el turno según hora de entrada y salida
# ==============================================================
def determinar_turno(hora_entrada, hora_salida):
    """
    Recibe la hora de entrada y salida en formato entero (0-23)
    y devuelve el nombre del turno asignado.
    
    Reglas:
        Turno A:  07:00  a  15:00
        Turno B:  15:00  a  23:00
        Turno C:  23:00  a  07:00 (siguiente día)
    """
    if 7 <= hora_entrada < 15:
        return "Turno A (07:00 a 15:00)"
    elif 15 <= hora_entrada < 23:
        return "Turno B (15:00 a 23:00)"
    else:
        return "Turno C (23:00 a 07:00)"

# ==============================================================
# FUNCIÓN: Calcular horas trabajadas en un día
# ==============================================================
def calcular_horas_diarias(entrada, salida):
    """
    Calcula cuántas horas se trabajó en un día.
    Maneja el caso del Turno C que cruza la medianoche.
    """
    if salida > entrada:
        horas = salida - entrada
    else:
        # Caso especial: cruza la medianoche
        horas = (24 - entrada) + salida
    return horas

# ==============================================================
# FUNCIÓN: Clasificar jornada según horas totales
# ==============================================================
def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"

# ==============================================================
# MÓDULO PRINCIPAL: Ingreso de datos
# ==============================================================

print("=" * 70)
print("         SISTEMA DE REGISTRO DE HORARIOS SEMANALES")
print("=" * 70)

# Lista para almacenar todos los datos de cada trabajador
trabajadores = []

# Cantidad de trabajadores a registrar
cantidad = int(input("Ingrese la cantidad de trabajadores a registrar: "))
print()

# Bucle para ingresar los datos de cada trabajador
for i in range(cantidad):
    print(f"--- TRABAJADOR {i + 1} ---")
    nombre = input("Nombre del trabajador: ")
    
    print("\nIngrese la programación de horario para cada día de la semana:")
    print("  Turno A:  07:00 a 15:00")
    print("  Turno B:  15:00 a 23:00")
    print("  Turno C:  23:00 a 07:00")
    print()
    
    # Almacenamos datos de la semana
    horas_semanales = []
    turnos_diarios = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    for dia in dias:
        print(f"  {dia}:")
        entrada = int(input(f"    Hora de entrada (formato 24h, ej: 7, 15, 23): "))
        salida = int(input(f"    Hora de salida (formato 24h): "))
        
        # Determinamos el turno y las horas de ese día
        turno = determinar_turno(entrada, salida)
        horas = calcular_horas_diarias(entrada, salida)
        
        turnos_diarios.append(turno)
        horas_semanales.append(horas)
        print(f"    → {turno} | Horas trabajadas hoy: {horas}")
        print()
    
    # Calculamos el total de horas de la semana
    total_semanal = sum(horas_semanales)
    clasificacion = clasificar_jornada(total_semanal)
    
    # Guardamos toda la información del trabajador
    trabajadores.append({
        "nombre": nombre,
        "turnos": turnos_diarios,
        "horas_diarias": horas_semanales,
        "total_horas": total_semanal,
        "clasificacion": clasificacion
    })
    
    print("-" * 70)
    print()

# ==============================================================
# GENERAR INFORME FINAL
# ==============================================================

print("\n" + "=" * 70)
print("                INFORME FINAL SEMANAL")
print("=" * 70)
print(f"{'N°':<3} {'Nombre':<18} {'Turno predominante':<30} {'Horas Semanales':<18} {'Clasificación'}")
print("-" * 70)

for idx, datos in enumerate(trabajadores, 1):
    # Encontramos el turno que más se repitió en la semana
    turno_predominante = max(set(datos["turnos"]), key=datos["turnos"].count)
    
    print(f"{idx:<3} {datos['nombre']:<18} {turno_predominante:<30} {datos['total_horas']:<18} {datos['clasificacion']}")

print("=" * 70)
print(" Proceso finalizado correctamente.")