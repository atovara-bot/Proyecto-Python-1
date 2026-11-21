
# ============================================================
# Archivo: ejercicio7_exploracion.py
# Curso: SOFT-01 Principios de Programación 1
# Sección: SCV0
# Integrantes: Samuel Castillo Maroto, Josseline Monge Picado, Anthony Tovar Araya
# Versión: 1.0
# Descripción: Programa para realizar actividades de
# exploración científica, controlar los recursos disponibles
# y llevar un registro de los puntos obtenidos.
# ============================================================



# Constantes de las actividades científicas

ENERGIA_TERRENO = 8
PUNTOS_TERRENO = 10

ENERGIA_MUESTRA = 12
PROVISIONES_MUESTRA = 2
PUNTOS_MUESTRA = 20

ENERGIA_OBSERVACION = 5
PUNTOS_OBSERVACION = 8



# Entrada de datos
energia_disponible = int(input("Ingrese la energía disponible: "))
provisiones_disponibles = int(input("Ingrese las provisiones disponibles: "))



# Inicialización de contadores y acumulador
puntos_cientificos = 0
actividades_realizadas = 0
muestras_recolectadas = 0

# Variables para controlar el menú
opcion = 0
exploracion_activa = True



# Menú de actividades científicas
while exploracion_activa:
    print("\nACTIVIDADES DE EXPLORACIÓN CIENTÍFICA")
    print("1. Analizar terreno")
    print("2. Recolectar muestra")
    print("3. Realizar observación")
    print("4. Finalizar exploración")

    opcion = int(input("Seleccione una opción: "))


    # Selección de actividades científicas
    match opcion:
        case 1:
            if energia_disponible >= ENERGIA_TERRENO:
                energia_disponible = energia_disponible - ENERGIA_TERRENO
                puntos_cientificos = puntos_cientificos + PUNTOS_TERRENO
                actividades_realizadas = actividades_realizadas + 1

                print("Actividad realizada: Analizar terreno. Puntos obtenidos: 10")
            else:
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                exploracion_activa = False


        case 2:
            if energia_disponible >= ENERGIA_MUESTRA and provisiones_disponibles >= PROVISIONES_MUESTRA:
                energia_disponible = energia_disponible - ENERGIA_MUESTRA
                provisiones_disponibles = provisiones_disponibles - PROVISIONES_MUESTRA
                puntos_cientificos = puntos_cientificos + PUNTOS_MUESTRA
                actividades_realizadas = actividades_realizadas + 1
                muestras_recolectadas = muestras_recolectadas + 1

                print("Actividad realizada: Recolectar muestra. Puntos obtenidos: 20")
            else:
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                exploracion_activa = False


        case 3:
            if energia_disponible >= ENERGIA_OBSERVACION:
                energia_disponible = energia_disponible - ENERGIA_OBSERVACION
                puntos_cientificos = puntos_cientificos + PUNTOS_OBSERVACION
                actividades_realizadas = actividades_realizadas + 1

                print("Actividad realizada: Realizar observación. Puntos obtenidos: 8")
            else:
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                exploracion_activa = False


        case 4:
            exploracion_activa = False


        case _:
            print("Opción no válida.")


# Resumen final de la exploración
print("\nRESUMEN FINAL DE LA EXPLORACIÓN")
print("Actividades realizadas:", actividades_realizadas)
print("Muestras recolectadas:", muestras_recolectadas)
print("Puntos científicos:", puntos_cientificos)
print("Energía restante:", energia_disponible, "unidades")
print("Provisiones restantes:", provisiones_disponibles, "unidades")






        





