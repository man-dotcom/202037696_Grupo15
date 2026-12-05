# 202037696_Grupo15 - Sistema integrado de monitoreo industrial

Curso Lenguajes Interpretados (202037696), UNAD. Tarea 5.
Autor: Santiago Sanchez Galindo.

## Estructura

| Ruta | Contenido |
|---|---|
| `aportes/` | Scripts de las Tareas 2, 3 y 4 antes de integrar |
| `sistema/` | Sistema integrado y normalizado (PEP 8) |
| `main.py` | Menú principal |
| `medir_rendimiento.py` | Marcas de tiempo (original vs. optimizado) |
| `tests/` | Pruebas funcionales |

## Uso (Python 3.8 o superior)

    python main.py
    python -m unittest -v
    python medir_rendimiento.py
    pip install pycodestyle
    python -m pycodestyle sistema tests main.py medir_rendimiento.py

La carpeta `aportes/` conserva el código sin normalizar como evidencia.

## Accesibilidad (DUA)

En `sistema/configuracion.py` se activan la etiqueta textual, la alarma
sonora y el lenguaje sencillo.
