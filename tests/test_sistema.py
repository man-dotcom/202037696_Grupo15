"""Pruebas funcionales del sistema integrado."""

import contextlib
import io
import unittest

from sistema.control_presion import evaluar_presion, simular_control
from sistema.mapa_registros import consultar_registro
from sistema.monitor_histeresis import (crear_historico,
                                        verificar_cambios_histeresis)


class PruebasSistema(unittest.TestCase):
    """Verifica que la integración conserve el comportamiento."""

    def test_rangos_de_presion(self):
        casos = {1.5: "inyeccion", 2.0: "nominal", 4.5: "nominal",
                 5.0: "purga", 6.0: "ruptura"}
        for presion_bar, esperado in casos.items():
            self.assertEqual(evaluar_presion(presion_bar)[0], esperado)

    def test_simulacion_igual_a_tarea_2(self):
        presion_bar = 1.5
        for _ in range(10):
            if presion_bar < 2.0:
                presion_bar += 0.5
            elif presion_bar <= 4.5:
                presion_bar += 0.1
            else:
                presion_bar -= 0.8
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertAlmostEqual(simular_control(), presion_bar)

    def test_consulta_segura(self):
        self.assertEqual(consultar_registro("0x3b")[0], "0x3B")
        self.assertEqual(consultar_registro("pwr_mgmt_1")[0], "0x6B")
        self.assertEqual(consultar_registro("0x99"), (None, None))

    def test_historico(self):
        historico_bar = crear_historico()
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            verificar_cambios_histeresis(historico_bar, 5.6)
        self.assertEqual(len(historico_bar), 15001)
        self.assertIn("Presion alta", salida.getvalue())


if __name__ == "__main__":
    unittest.main()
