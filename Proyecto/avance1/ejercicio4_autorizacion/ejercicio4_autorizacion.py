# ------------------------------------------
# Universidad Cenfotec
# ------------------------------------------

# Ejercicio #4
# ------------------------------------------

# Integrantes:
# - Samuel Castillo Maroto
# - Josseline Monge Picado
# - Anthony Tovar Araya

# ------------------------------------------

# Descripción:
# La agencia necesita realizar una verificación
# general antes de permitir el lanzamiento
# Se debe utilizar una estructura condicional
# doble sin condicionales anidadas

# Datos solicitados:
# - Combustible disponible
# - Combustible requerido para llegar al destino
# - Combustible requerido para regresar
# - Oxigeno disponible y oxigeno requerido
# - Energia disponible y energia requerida
# - Provisiones disponibles y provisiones requeridas

# ------------------------------------------

# Tabla de variables -----------------------------------------------------------------------------------|
# -------------------------------|-----------|----------------------------------------------------------|
#   Variables                    |   Tipo    |  Descripcion                                             |
# -------------------------------|-----------|----------------------------------------------------------|
#  Combustible_disponible        |    int    | Cantidad de combustible disponible en el cohete          |
#  Combustible_requerido_destino |    int    | Cantidad de combustible requerida para llegar al destino |
#  Combustible_requerido_regreso |    int    | Cantidad de combustible requerida para regresar          |
#  Oxigeno_disponible            |    int    | Cantidad de oxigeno disponible en el cohete              |
#  Oxigeno_requerido             |    int    | Cantidad de oxigeno requerida para el viaje              |
#  Energia_disponible            |    int    | Cantidad de energia disponible en el cohete              |
#  Energia_requerida             |    int    | Cantidad de energia requerida para el viaje              |
#  Provisiones_disponibles       |    int    | Cantidad de provisiones disponibles en el cohete         |
#  Provisiones_requeridas        |    int    | Cantidad de provisiones requeridas para el viaje         |
#  Autorización                  |    int    | Autorización del cohete                                  |
# -------------------------------|-----------|----------------------------------------------------------|


# ------------------------------------------

# Desarrollo del codigo:

print("Verificación de lanzamiento de cohete\n")
print("Ingrese los datos solicitados acontinuación:\n")

Combustible_disponible        = int(input("Combustible disponible: "))
Combustible_requerido_destino = int(input("Combustible requerido para llegar al destino: "))
Combustible_requerido_regreso = int(input("Combustible requerido para regresar: "))
Oxigeno_disponible            = int(input("Oxigeno disponible: "))
Oxigeno_requerido             = int(input("Oxigeno requerido: "))
Energia_disponible            = int(input("Energia disponible: "))
Energia_requerida             = int(input("Energia requerida: "))
Provisiones_disponibles       = int(input("Provisiones disponibles: "))
Provisiones_requeridas        = int(input("Provisiones requeridas: "))

Autorización = 0

Combustible_total_requerido = Combustible_requerido_destino + Combustible_requerido_regreso + 10

if Combustible_disponible >= Combustible_total_requerido:
    Autorización = Autorización + 1
    
if Oxigeno_disponible >= Oxigeno_requerido:
    Autorización = Autorización + 1
    
if Energia_disponible >= Energia_requerida:
    Autorización = Autorización + 1
    
if Provisiones_disponibles >= Provisiones_requeridas:
    Autorización = Autorización + 1
    
if Autorización == 4:
    print("\nLanzamiento autorizado")
else:
    print("\nLanzamiento no autorizado. La misión debe ser revisada")
    
# ------------------------------------------