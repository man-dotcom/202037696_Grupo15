"""Punto de entrada del sistema integrado de monitoreo."""

from sistema.control_presion import simular_control
from sistema.mapa_registros import iniciar_consultas
from sistema.monitor_histeresis import (crear_historico,
                                        verificar_cambios_histeresis)


def demostrar_histeresis():
    """Procesa cinco lecturas de ejemplo del transductor."""
    historico_bar = crear_historico()
    for lectura_bar in (1.2, 3.4, 5.6, 2.1, 4.5):
        print(f"\nLectura: {lectura_bar} bar")
        verificar_cambios_histeresis(historico_bar, lectura_bar)


def main():
    """Muestra el menú principal."""
    opciones = {
        "1": ("Control de presión de gas", simular_control),
        "2": ("Consulta de registros MPU6050", iniciar_consultas),
        "3": ("Monitoreo de histéresis", demostrar_histeresis),
    }
    while True:
        print("\n=== Sistema integrado de monitoreo ===")
        for clave, (titulo, _) in opciones.items():
            print(f"{clave}. {titulo}")
        print("0. Salir")
        eleccion = input("Opción: ").strip()
        if eleccion == "0":
            break
        if eleccion in opciones:
            opciones[eleccion][1]()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
