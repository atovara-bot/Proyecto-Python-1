# ============================================================
# Archivo: ejercicio1_recursos.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV0
# Integrantes: Samuel Castillo Maroto, Josseline Monge Picado, Anthony Tovar Araya
# Fecha: 18/10/2026        Versión: 1.0
# Descripción: Calcula los recursos necesarios para una misión.
# ============================================================

RESERVA_DE_COMBUSTIBLE = 10

combustible_disponible = int(input("Cantidad de combustible disponible: "))
combustible_de_ida = int(input("Cantidad de combustible requerida para llegar al destino: "))
combustible_de_regreso = int(input("Cantidad de combustible requerida para regreso: "))

combustible_total_requerido = combustible_de_ida + combustible_de_regreso + RESERVA_DE_COMBUSTIBLE
combustible_adicional = combustible_disponible - combustible_total_requerido

if combustible_adicional < 10:
    print("Advertencia: el margen adicional de combustible es bajo.")

print()
print("Combustible disponible: ", combustible_disponible)
print("Combustible requerido para llegar: ", combustible_de_ida)
print("Combustible requerido para regresar: ", combustible_de_regreso)
print("Reserva de emergencia: ", RESERVA_DE_COMBUSTIBLE)
print("Combustible total requerido: ", combustible_total_requerido)
print("Combustible adicional disponible después de cubrir la misión: ", combustible_adicional)
print()