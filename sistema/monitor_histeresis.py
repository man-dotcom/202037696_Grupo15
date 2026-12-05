"""Monitoreo de histéresis en presión hidráulica (versión optimizada)."""

from sistema import configuracion as cfg
from sistema.avisos import emitir_aviso


def crear_historico():
    """Devuelve una copia independiente del histórico base."""
    return list(cfg.HISTORICO_BASE_BAR)


def verificar_cambios_histeresis(historico_bar, lectura_bar):
    """Registra la lectura sin copiar el histórico y emite el estado."""
    historico_bar.append(lectura_bar)
    if lectura_bar > cfg.UMBRAL_PRESION_ALTA_BAR:
        emitir_aviso("alta", "alerta")
    else:
        emitir_aviso("estable", "normal")
