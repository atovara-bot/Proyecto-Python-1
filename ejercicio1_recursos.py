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
# El regreso dura lo mismo que la ida, por eso usa los mismos días
combustible_ida = dias_viaje * CONSUMO_COMBUSTIBLE_DIARIO