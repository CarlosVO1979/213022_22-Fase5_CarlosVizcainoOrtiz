# ==========================================================
# Nombre: Carlos Roberto Vizcaino Ortiz
#=========================================================
# Programa: Ingenieria Electronica UNAD - ZCAR
# Codigo Fuente: Propia Autoria
#==========================================================
# ==============================================================
# Sistema de Registro de Horarios Semanales (versión corregida)
# ==============================================================

trabajadores = [
    "Carlos Pérez",
    "María Gómez",
    "Juan Rodríguez",
    "Ana Martínez"
]

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

def determinar_turno(hora_entrada):
    if 7 <= hora_entrada < 15:
        return "Turno A (07:00 a 15:00)"
    elif 15 <= hora_entrada < 23:
        return "Turno B (15:00 a 23:00)"
    else:
        return "Turno C (23:00 a 07:00)"

def a_minutos(hora, minuto):
    """Convierte (hora, minuto) a minutos desde las 00:00."""
    return hora * 60 + minuto

def calcular_minutos_diarios(entrada_min, salida_min):
    """Duración del turno en minutos (soporta turnos que cruzan medianoche)."""
    if salida_min > entrada_min:
        return salida_min - entrada_min
    else:
        return (24 * 60 - entrada_min) + salida_min

def format_hhmm(minutos):
    """Formatea una cantidad de minutos como 'Xh YYmin' o 'Xh' si no hay resto."""
    horas, resto = divmod(minutos, 60)
    if resto == 0:
        return f"{horas}h"
    return f"{horas}h {resto:02d}min"

def calcular_horas_extras(total_minutos, jornada_minutos):
    """Devuelve los minutos extras (0 si no hay)."""
    if total_minutos > jornada_minutos:
        return total_minutos - jornada_minutos
    return 0

def leer_hora(mensaje):
    """Pide 'HH:MM' y devuelve (hora, minuto) con rangos validados."""
    while True:
        texto = input(mensaje).strip()
        partes = texto.split(":")
        if len(partes) != 2:
            print("     Formato inválido. Use HH:MM (ejemplo 07:30).")
            continue
        try:
            h = int(partes[0])
            m = int(partes[1])
        except ValueError:
            print("    ⚠ Ingrese números enteros válidos.")
            continue
        if 0 <= h <= 23 and 0 <= m <= 59:
            return h, m
        print("    ⚠ Hora entre 0-23 y minutos entre 0-59.")

def leer_jornada_ordinaria():
    """Pide la jornada pactada en minutos (por defecto 40 h semanales)."""
    respuesta = input("¿Jornada ordinaria distinta a 40 horas semanales? (s/n): ").strip().lower()
    if respuesta in ("s", "si"):
        while True:
            try:
                horas = int(input("Ingrese las horas pactadas: ").strip())
            except ValueError:
                print(" La jornada pactada debe ser un número entero válido.")
                continue
            if 1 <= horas <= 60:
                return horas * 60
            print(" La jornada pactada debe estar entre 1 y 60 horas.")
    return 40 * 60

# ----------------------
# Programa Principal
# ----------------------

print("=" * 65)
print("       SISTEMA DE REGISTRO DE HORARIOS SEMANALES")
print("=" * 65)
print()

jornada_ordinaria = leer_jornada_ordinaria()
print(f" Jornada ordinaria: {jornada_ordinaria} horas semanales")
print()

resultados = []

for nombre in trabajadores:
    print(f"--- {nombre} ---")
    print()

    minutos_semanales = []
    turnos_diarios = []

    for dia in dias:
        print(f"  {dia}:")
        h_in, m_in = leer_hora("    Hora de entrada (HH:MM): ")
        h_out, m_out = leer_hora("    Hora de salida  (HH:MM): ")

        entrada_min = a_minutos(h_in, m_in)
        salida_min = a_minutos(h_out, m_out)

        while entrada_min == salida_min:
            print("     La entrada y la salida no pueden ser la misma hora.")
            h_in, m_in = leer_hora("    Hora de entrada (HH:MM): ")
            h_out, m_out = leer_hora("    Hora de salida  (HH:MM): ")
            entrada_min = a_minutos(h_in, m_in)
            salida_min = a_minutos(h_out, m_out)

        turno = determinar_turno(h_in)
        minutos = calcular_minutos_diarios(entrada_min, salida_min)

        turnos_diarios.append(turno)
        minutos_semanales.append(minutos)

        print(f"    → {turno} | Duración: {format_hhmm(minutos)}")
        print()

    total_semanal = sum(minutos_semanales)
    extras = calcular_horas_extras(total_semanal, jornada_ordinaria)
    turno_predominante = max(set(turnos_diarios), key=turnos_diarios.count)

    resultados.append({
        "nombre": nombre,
        "turno": turno_predominante,
        "horas_totales": total_semanal,
        "horas_extras": extras
    })

    print("-" * 65)
    print()

# ----------------------
# Informe Final
# ----------------------

print("\n" + "=" * 65)
print("              INFORME FINAL SEMANAL")
print("=" * 65)
print(f"{'N°':<3} {'Nombre':<18} {'Turno':<25} {'Horas Totales Sem.':<12} {'¿Sobre Tiempo?'}")
print("-" * 65)

for idx, datos in enumerate(resultados, 1):
    etiqueta = ("SÍ (" + format_hhmm(datos["horas_extras"]) + ")"
                if datos["horas_extras"] > 0 else "Horario Estandar")
    print(f"{idx:<3} {datos['nombre']:<18} {datos['turno']:<25} {format_hhmm(datos['horas_totales']):<12} {etiqueta}")

print("=" * 65)
print(" Realizado por: Carlos Roberto Vizcaino Ortiz")
print(" Programa: Ingenieria Electronica")
