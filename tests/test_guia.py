"""Pruebas de la Guía del Examen Final: los 131 numerales y su integración con la interfaz."""
import math
import os
import sys
import unittest
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from core.guia import TOTAL, resolver, ejercicio
from core.guia import extras
from core.guia.banco import DATOS


class TestBancoGuia(unittest.TestCase):
    def test_estan_los_131_numerales(self):
        self.assertEqual(TOTAL, 131)
        self.assertEqual(sorted(DATOS), list(range(1, 132)))
        self.assertEqual(ejercicio(55)["tipo"], "Problema")
        self.assertEqual(ejercicio(55)["minutos"], 10)
        self.assertEqual(ejercicio(87)["minutos"], 5)

    def test_todos_se_resuelven_y_verifican(self):
        for n in range(1, TOTAL + 1):
            with self.subTest(numeral=n):
                s = resolver(n)
                self.assertIsNone(s.error)
                self.assertTrue(s.respuesta, "sin respuesta")
                self.assertTrue(s.objetivo)
                self.assertIsNot(s.verificado, False, "la verificación falló")


class TestRespuestasConocidas(unittest.TestCase):
    def test_sistemas(self):
        self.assertIn("x₁ = 20", resolver(59).respuesta[2])
        self.assertTrue(any("(2, 1)" in r for r in resolver(11).respuesta))
        self.assertIn("Inconsistente", resolver(7).respuesta[0])

    def test_balanceo(self):
        casos = {51: [2, 3, 4, 3], 52: [3, 1, 1, 3, 3], 53: [2, 1, 3, 1, 1], 54: [1, 6, 2, 3], 55: [6, 6, 1, 6]}
        for n, esperado in casos.items():
            r = extras.balancear(DATOS[n][1]["reactivos"], DATOS[n][1]["productos"])
            self.assertEqual(r["coeficientes"], esperado, n)

    def test_parametro_h_y_red(self):
        self.assertIn("h = 5", resolver(43).respuesta[0])
        self.assertTrue(any("x₂ = 50, x₃ = 40, x₄ = 50, x₅ = 60" in r for r in resolver(56).respuesta))

    def test_leontief(self):
        r = extras.leontief(DATOS[58][1]["tabla"], 2, 100)
        self.assertEqual(r["precios"], [F(2200, 73), F(5200, 73), F(100)])

    def test_unidad_ii(self):
        self.assertIn("−24", resolver(76).respuesta[0])
        self.assertIn("NO es invertible", resolver(78).respuesta[0])
        self.assertIn("x₁ = −3", resolver(90).respuesta[0])

    def test_unidad_iv(self):
        referencias = {109: 2.09455148, 110: 0.68232780}
        for n, raiz in referencias.items():
            self.assertAlmostEqual(float(resolver(n).respuesta[0].split("=")[1].split()[0]), raiz, places=3)
        self.assertIn("NO se cumple", resolver(113).respuesta[1])
        self.assertIn("2.236068", resolver(125).respuesta[0])
        self.assertIn("(107)₁₀", resolver(101).respuesta[0])
        maclaurin = extras.maclaurin_exp(0.5, 0.05, 1.648721)
        self.assertEqual(maclaurin["cumple"], 6)
        self.assertTrue(math.isclose(maclaurin["filas"][-1]["aprox"], 1.648697917, rel_tol=1e-9))


class TestGuiaInterfaz(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from PyQt6.QtWidgets import QApplication
        from gui.main_window import MainWindow
        cls.app = QApplication.instance() or QApplication([])
        cls.w = MainWindow()

    def test_mostrar_y_modo_practica(self):
        g = self.w.guia_widget
        self.w.activar_modulo(self.w.modulos.index(g))
        g.mostrar(87)
        self.assertEqual(g.lbl_numero.text(), "87")
        self.assertIn("Paso a paso", g.texto.toPlainText())
        g.selector_modo.seleccionar(1)
        g._cambiar_modo(1)
        self.assertNotIn("Paso a paso", g.texto.toPlainText())
        g.selector_modo.seleccionar(0)
        g._cambiar_modo(0)

    def test_ruleta_cae_en_un_numeral_y_arranca_reloj(self):
        g = self.w.guia_widget
        g.girar_ruleta()
        while g._ruleta_pasos:
            g.timer_ruleta.stop()
            g._paso_ruleta()
        self.assertTrue(1 <= g.actual <= 131)
        self.assertTrue(g.reloj.isActive())
        g._detener_reloj()

    def test_buscador(self):
        g = self.w.guia_widget
        g.buscador.setText("Cramer")
        self.assertEqual(g.lista.count(), 6)
        g.buscador.setText("12")
        self.assertTrue(all(g.lista.item(i).text().strip().startswith("12") for i in range(g.lista.count())))
        g.buscador.clear()

    def test_abrir_en_cada_modulo(self):
        g = self.w.guia_widget
        destinos = {1: self.w.ecuaciones_widget, 31: self.w.operaciones_widget, 41: self.w.operaciones_widget,
                    47: self.w.operaciones_widget, 69: self.w.determinantes_widget, 79: self.w.operaciones_widget,
                    82: self.w.operaciones_widget, 90: self.w.determinantes_widget, 96: self.w.lu_widget,
                    101: self.w.metodos_numericos_widget, 106: self.w.metodos_numericos_widget,
                    109: self.w.metodos_numericos_widget, 117: self.w.newton_widget, 126: self.w.iterativos_widget}
        for n, widget in destinos.items():
            with self.subTest(numeral=n):
                g.mostrar(n)
                g.abrir_modulo()
                self.assertIs(self.w.stack.currentWidget(), widget)
                if n == 109:
                    # Se calculó en el módulo con los datos de la guía
                    self.assertIn("Raíz hallada", widget.res_biseccion.resumen.titulo.text())
                if n == 1:
                    self.assertEqual(widget.spin_m.value(), 3)
        # Bisección abierta desde la guía usa el criterio de la guía
        self.assertEqual(self.w.metodos_numericos_widget.criterio_biseccion(), "porcentual")
        self.assertEqual(self.w.iterativos_widget.criterio_actual(), "porcentual")


if __name__ == "__main__":
    unittest.main()
