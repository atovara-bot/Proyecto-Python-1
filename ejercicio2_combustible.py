combustible_disponible = int(input("Cantidad de combustible disponible: "))
combustible_de_ida = int(input("Cantidad de combustible requerida para llegar al destino: "))
combustible_de_regreso = int(input("Cantidad de combustible requerida para regreso: "))

reserva = 10

combustible_total_requerido = combustible_de_ida + combustible_de_regreso + reserva
combustible_adicional = combustible_disponible - combustible_total_requerido

if combustible_adicional < 10:
    print("Advertencia: el margen adicional de combustible es bajo")

print()
print("Combustible disponible: ", combustible_disponible)
print("Combustible requerido para llegar: ", combustible_de_ida)
print("Combustible requerido para regresar: ", combustible_de_regreso)
print("Reserva de emergencia: ", reserva)
print("Combustible total requerido: ", combustible_total_requerido)
print("Combustible adicional disponible después de cubrir la misión: ", combustible_adicional)
print()




