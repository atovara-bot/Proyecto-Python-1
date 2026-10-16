# Archivo: ejercicio3.py
# Curso: SOFT-01 Principios de Programación 1
# Sección: SCV0
# Integrante: Josselinne Monge Picado
# Fecha: 12/10/2026
# Versión: 1.0
# Descripción: Verifica si la nave posee suficiente oxígeno
# y provisiones para mantener a la tripulación.
# ============================================================




# Entrada de datos
oxigeno_disponible = int(input("Ingrese el oxígeno disponible: "))
oxigeno_requerido = int(input("Ingrese el oxígeno requerido: "))
provisiones_disponibles = int(input("Ingrese las provisiones disponibles: "))
provisiones_requeridas = int(input("Ingrese las provisiones requeridas: "))

# Verificación de los recursos de la tripulación
if oxigeno_disponible >= oxigeno_requerido and provisiones_disponibles >= provisiones_requeridas:
    
    print("La nave posee recursos suficientes para la tripulación.")

else:
    print("La nave no posee recursos suficientes para la tripulación.")