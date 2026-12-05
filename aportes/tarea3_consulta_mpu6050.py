# Consulta segura del mapa de registros del MPU6050
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}
 
MAX_INTENTOS = 5   # Control numérico: consultas
MAX_BUSQUEDA = 50  # Control numérico: tope de búsqueda
 
 
def normalizar(texto):
    texto = texto.strip().upper()
    if texto.startswith("0X"):
        return "0x" + texto[2:]
    return texto
 
 
def buscar_por_nombre(nombre):
    contador = 0
    for direccion, datos in registro_mpu.items():
        contador += 1
        if contador > MAX_BUSQUEDA:
            break
        actual = datos.get("register_name", "").upper()
        if actual == nombre.strip().upper():
            return direccion, datos
    return None, None
 
 
def consultar(entrada):
    direccion = normalizar(entrada)
    datos = registro_mpu.get(direccion)
    if datos is None:
        direccion, datos = buscar_por_nombre(entrada)
    return direccion, datos
 
 
def mostrar(direccion, datos):
    nombre = datos.get("register_name", "N/D")
    frec = datos.get("sampling_rate", "N/D")
    mascara = datos.get("bit_mask")
    if isinstance(mascara, int):
        mascara = f"0x{mascara:02X}"
    print("\n--- Especificaciones del registro ---")
    print(f"Dirección       : {direccion}")
    print(f"Nombre          : {nombre}")
    print(f"Máscara de bits : {mascara}")
    print(f"Frecuencia      : {frec}")
 
 
def main():
    print("=== Consulta de registros MPU6050 ===")
    print("Ingrese dirección hex (ej. 0x3B) o nombre")
    print("(ej. PWR_MGMT_1). 'salir' para terminar.")
    intentos = 0
    while intentos < MAX_INTENTOS:
        aviso = f"\nConsulta {intentos+1}/{MAX_INTENTOS}: "
        texto = input(aviso)
        if texto.strip().lower() == "salir":
            print("Programa finalizado.")
            return
        intentos += 1
        if not texto.strip():
            print("Error: entrada vacía.")
            continue
        direccion, datos = consultar(texto)
        if datos is None:
            print(f"Error: '{texto.strip()}' no existe.")
        else:
            mostrar(direccion, datos)
    print(f"\nLímite de {MAX_INTENTOS} consultas alcanzado.")
 
 
if __name__ == "__main__":
    main()
