"""Consulta segura del mapa de registros del sensor MPU6050."""

from sistema import configuracion as cfg


def normalizar_direccion(texto):
    """Convierte una dirección hexadecimal al formato 0xNN."""
    texto = texto.strip().upper()
    if texto.startswith("0X"):
        return "0x" + texto[2:]
    return texto


def consultar_registro(entrada):
    """Busca por dirección o nombre; devuelve (dirección, datos)."""
    direccion = normalizar_direccion(entrada)
    datos = cfg.REGISTROS_MPU6050.get(direccion)
    if datos is not None:
        return direccion, datos
    nombre_buscado = entrada.strip().upper()
    for direccion, datos in cfg.REGISTROS_MPU6050.items():
        if datos.get("register_name") == nombre_buscado:
            return direccion, datos
    return None, None


def mostrar_registro(direccion, datos):
    """Imprime las especificaciones de un registro."""
    mascara = datos.get("bit_mask", 0)
    print("\n--- Especificaciones del registro ---")
    print(f"Dirección       : {direccion}")
    print(f"Nombre          : {datos.get('register_name', 'N/D')}")
    print(f"Máscara de bits : 0x{mascara:02X}")
    print(f"Frecuencia      : {datos.get('sampling_rate', 'N/D')}")


def iniciar_consultas():
    """Atiende hasta MAX_INTENTOS consultas desde la terminal."""
    print("Ingrese dirección (ej. 0x3B), nombre o 'salir'.")
    for intento in range(1, cfg.MAX_INTENTOS + 1):
        texto = input(f"\nConsulta {intento}/{cfg.MAX_INTENTOS}: ")
        if texto.strip().lower() == "salir":
            return
        direccion, datos = consultar_registro(texto)
        if datos is None:
            print(f"Error: '{texto.strip()}' no existe.")
        else:
            mostrar_registro(direccion, datos)
