# ESCENARIO 2: Dosificación de Presión en Red de Gas Natural
# Inicialización de la variable física del sistema
presion = 1.5

for lectura in range(1, 11):
    print(f"\n--- Lectura #{lectura} ---")

    # 1. Validación de seguridad crítica (Límite de ruptura)
    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break

    # 2. Control de rangos operativos según el datasheet
    if presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5
    elif presion >= 2.0 and presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8
