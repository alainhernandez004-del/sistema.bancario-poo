"""Pruebas mínimas del examen. Ejecutar: python -m unittest -v"""
import os
import tempfile
import unittest

from db.repositorio import RepositorioBanco
from modelos.excepciones import CuentaNoExiste, ImporteInvalido, SaldoInsuficiente, TitularInvalido
from servicios.banco import ServicioBancario


class PruebasBanco(unittest.TestCase):
    def setUp(self):
        fd, self.ruta = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        self.repo = RepositorioBanco(self.ruta)
        self.srv = ServicioBancario(self.repo)

    def tearDown(self):
        self.repo.cerrar()
        os.remove(self.ruta)

    def test_01_apertura_inicia_en_cero(self):
        c = self.srv.abrir_cuenta("Ana Pérez")
        self.assertEqual(self.srv.buscar_cuenta(c.numero).saldo_centavos, 0)

    def test_02_deposito_y_retiro(self):
        c = self.srv.abrir_cuenta("Ana Pérez")
        self.srv.depositar(c.numero, "1000.00")
        self.srv.retirar(c.numero, "350.00")
        self.assertEqual(self.srv.buscar_cuenta(c.numero).saldo_centavos, 65000)

    def test_03_rechazos_conservan_saldo_e_historial(self):
        c = self.srv.abrir_cuenta("Ana Pérez")
        self.srv.depositar(c.numero, "1000.00")
        self.srv.retirar(c.numero, "350.00")
        with self.assertRaises(SaldoInsuficiente):
            self.srv.retirar(c.numero, "700.00")
        for malo in ("abc", "-5", "0", "10.999", "", "1e3"):
            with self.assertRaises(ImporteInvalido, msg=malo):
                self.srv.depositar(c.numero, malo)
        self.assertEqual(self.srv.buscar_cuenta(c.numero).saldo_centavos, 65000)
        self.assertEqual(len(self.srv.historial(c.numero)), 2)

    def test_04_persistencia_tras_reiniciar(self):
        c = self.srv.abrir_cuenta("Ana Pérez")
        self.srv.depositar(c.numero, "1000.00")
        self.srv.retirar(c.numero, "350.00")
        self.repo.cerrar()
        self.repo = RepositorioBanco(self.ruta)  # "reinicio" de la aplicación
        self.srv = ServicioBancario(self.repo)
        self.assertEqual(self.srv.buscar_cuenta(c.numero).saldo_centavos, 65000)
        self.assertEqual(len(self.srv.historial(c.numero)), 2)

    def test_05_retiro_exacto_deja_cero(self):
        c = self.srv.abrir_cuenta("Ana Pérez")
        self.srv.depositar(c.numero, "650.00")
        self.srv.retirar(c.numero, "650.00")
        self.assertEqual(self.srv.buscar_cuenta(c.numero).saldo_centavos, 0)

    def test_06_cuenta_inexistente(self):
        with self.assertRaises(CuentaNoExiste):
            self.srv.depositar("0000000000", "10")

    def test_07_titular_incompleto(self):
        for malo in ("", "   ", "Ana"):
            with self.assertRaises(TitularInvalido, msg=malo):
                self.srv.abrir_cuenta(malo)

    def test_08_numeros_unicos(self):
        nums = {self.srv.abrir_cuenta(f"Cliente Número{i}").numero for i in range(50)}
        self.assertEqual(len(nums), 50)


if __name__ == "__main__":
    unittest.main()
