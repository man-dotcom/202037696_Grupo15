"""Control de dosificación de presión en una red de gas natural."""

from sistema import configuracion as cfg
from sistema.avisos import emitir_aviso


def evaluar_presion(presion_bar):
    """Devuelve (clave del aviso, nivel, variación de presión en bar)."""
    if presion_bar >= cfg.PRESION_RUPTURA_BAR:
        return "ruptura", "critico", 0.0
    if presion_bar < cfg.PRESION_MINIMA_BAR:
        return "inyeccion", "alerta", cfg.INCREMENTO_INYECCION_BAR
    if presion_bar <= cfg.PRESION_MAXIMA_NOMINAL_BAR:
        return "nominal", "normal", cfg.INCREMENTO_NOMINAL_BAR
    return "purga", "alerta", -cfg.DECREMENTO_PURGA_BAR


def simular_control(presion_bar=cfg.PRESION_INICIAL_BAR):
    """Ejecuta el ciclo de lecturas y devuelve la presión final."""
    for lectura in range(1, cfg.TOTAL_LECTURAS + 1):
        print(f"\n--- Lectura #{lectura} ({presion_bar:.2f} bar) ---")
        clave, nivel, variacion_bar = evaluar_presion(presion_bar)
        emitir_aviso(clave, nivel)
        if clave == "ruptura":
            break
        presion_bar += variacion_bar
    return presion_bar
