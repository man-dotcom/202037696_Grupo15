"""Compara el tiempo de CPU del algoritmo original y el optimizado."""

import contextlib
import io
import platform
import time
import timeit

from sistema import configuracion as cfg

LECTURAS = 1000
REPETICIONES = 7


def ejecutar_original():
    """Reproduce la lógica ineficiente: copia el histórico completo."""
    historico_bar = list(cfg.HISTORICO_BASE_BAR)
    for indice in range(LECTURAS):
        lectura_bar = (indice % 10) * 0.7
        copia_bar = historico_bar.copy()
        copia_bar.append(lectura_bar)
        if lectura_bar > cfg.UMBRAL_PRESION_ALTA_BAR:
            print("Presion alta")
        else:
            print("Presion estable")
        historico_bar = copia_bar


def ejecutar_optimizado():
    """Lógica optimizada: inserción en sitio."""
    historico_bar = list(cfg.HISTORICO_BASE_BAR)
    for indice in range(LECTURAS):
        lectura_bar = (indice % 10) * 0.7
        historico_bar.append(lectura_bar)
        if lectura_bar > cfg.UMBRAL_PRESION_ALTA_BAR:
            print("Presion alta")
        else:
            print("Presion estable")


def medir(funcion):
    """Devuelve (mejor, promedio) en milisegundos."""
    with contextlib.redirect_stdout(io.StringIO()):
        tiempos = timeit.repeat(funcion, number=1, repeat=REPETICIONES,
                                timer=time.perf_counter)
    return min(tiempos) * 1000, sum(tiempos) / len(tiempos) * 1000


def main():
    """Imprime las marcas de tiempo y la reducción obtenida."""
    mejor_original, media_original = medir(ejecutar_original)
    mejor_optimizado, media_optimizado = medir(ejecutar_optimizado)
    reduccion = (1 - mejor_optimizado / mejor_original) * 100
    print(f"Python {platform.python_version()}")
    print(f"ORIGINAL   mejor: {mejor_original:.3f} ms"
          f" | promedio: {media_original:.3f} ms")
    print(f"OPTIMIZADO mejor: {mejor_optimizado:.3f} ms"
          f" | promedio: {media_optimizado:.3f} ms")
    print(f"Reducción: {reduccion:.2f} %")


if __name__ == "__main__":
    main()
