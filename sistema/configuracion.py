"""Parámetros del sistema y diccionario de registros del hardware.

Todo valor ajustable por el personal de planta se define aquí.
"""

# Red de gas natural (transductor XMLP010BC71F), presiones en bar.
PRESION_INICIAL_BAR = 1.5
PRESION_MINIMA_BAR = 2.0
PRESION_MAXIMA_NOMINAL_BAR = 4.5
PRESION_RUPTURA_BAR = 6.0
INCREMENTO_INYECCION_BAR = 0.5
INCREMENTO_NOMINAL_BAR = 0.1
DECREMENTO_PURGA_BAR = 0.8
TOTAL_LECTURAS = 10

# Histéresis de presión hidráulica.
UMBRAL_PRESION_ALTA_BAR = 5.0
HISTORICO_BASE_BAR = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000

# Accesibilidad (marco DUA): cada operario ajusta la forma del aviso.
MOSTRAR_ETIQUETA_TEXTO = True
ALARMA_SONORA = False
LENGUAJE_SENCILLO = False
ETIQUETAS = {
    "critico": "[!!! CRITICO]",
    "alerta": "[!! ALERTA]",
    "normal": "[OK NORMAL]",
}
MENSAJES = {
    "ruptura": ("CRÍTICO: Ruptura inminente. Abortar.",
                "PELIGRO. Detenga el proceso."),
    "inyeccion": ("Acción: Inyectando presión a la red",
                  "Presión baja. Se está subiendo."),
    "nominal": ("Acción: Flujo nominal estabilizado",
                "Todo está bien."),
    "purga": ("Acción: Purga de emergencia abierta",
              "Presión alta. Se está liberando."),
    "alta": ("Presion alta", "Presión alta. Revise el equipo."),
    "estable": ("Presion estable", "Presión correcta."),
}

# Mapa de registros del sensor MPU6050.
REGISTROS_MPU6050 = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}
MAX_INTENTOS = 5
