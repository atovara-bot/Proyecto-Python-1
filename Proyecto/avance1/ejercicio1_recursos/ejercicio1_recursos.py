# ============================================================
# Archivo: ejercicio1_recursos.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV0
# Integrantes: Samuel Castillo Maroto, Josseline Monge Picado, Anthony Tovar Araya
# Fecha: 18/10/2026        Versión: 1.0
# Descripción: Calcula los recursos necesarios para una misión.
# ============================================================

# --- Declaración de constantes ---
CONSUMO_COMBUSTIBLE_DIARIO = 8
RESERVA_COMBUSTIBLE = 10
CONSUMO_OXIGENO_TRIPULANTE = 2
OXIGENO_EMERGENCIA = 5
CONSUMO_ENERGIA_DIARIO = 5
ENERGIA_EXPLORACION = 10
CONSUMO_PROVISIONES_TRIPULANTE = 1
PROVISIONES_ADICIONALES = 3

# --- Entrada de datos ---
nombre_mision = input("Nombre de la misión: ")
cantidad_tripulantes = int(input("Cantidad de tripulantes: "))
dias_viaje = int(input("Días estimados para llegar al destino: "))

# --- Procesamiento ---
combustible_ida = dias_viaje * CONSUMO_COMBUSTIBLE_DIARIO
combustible_de_regreso = dias_viaje * CONSUMO_COMBUSTIBLE_DIARIO
combustible_total_requerido = combustible_ida + combustible_de_regreso + 10
oxigeno_requerido = dias_viaje * cantidad_tripulantes * CONSUMO_OXIGENO_TRIPULANTE + OXIGENO_EMERGENCIA
energia_requerida = dias_viaje * CONSUMO_ENERGIA_DIARIO + ENERGIA_EXPLORACION
provisiones_requeridas = dias_viaje * cantidad_tripulantes + PROVISIONES_ADICIONALES

print()
print("Mision: ", nombre_mision)
print("Tripulantes: ", cantidad_tripulantes)
print("Duracion estimada hasta el destino: ", dias_viaje)
print()
print("Combustible para llegar: ", combustible_ida)
print("Combustible para regresar: ", combustible_de_regreso)
print("Reserva de combustible: ", RESERVA_COMBUSTIBLE)
print("Combustible total requerido: ", combustible_total_requerido)
print()
print("Oxigeno requerido: ", oxigeno_requerido)
print("Energia requerida: ", energia_requerida)
print("Provisiones requeridas: ", provisiones_requeridas)