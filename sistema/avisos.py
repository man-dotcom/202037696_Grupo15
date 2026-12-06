"""Emisión de avisos accesibles para operarios de planta."""

from sistema import configuracion as cfg


def formatear_aviso(clave, nivel):
    """Devuelve el texto del aviso según las preferencias definidas."""
    tecnico, sencillo = cfg.MENSAJES[clave]
    texto = sencillo if cfg.LENGUAJE_SENCILLO else tecnico
    if cfg.MOSTRAR_ETIQUETA_TEXTO:
        texto = f"{cfg.ETIQUETAS[nivel]} {texto}"
    return texto


def emitir_aviso(clave, nivel):
    """Imprime el aviso y, si está activada, hace sonar la alarma."""
    print(formatear_aviso(clave, nivel))
    if cfg.ALARMA_SONORA and nivel != "normal":
        print("\a", end="")
