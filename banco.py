"""Capa de reglas bancarias: valida datos y coordina Cuenta + Repositorio."""
import random
import re
import sqlite3
from decimal import Decimal

from db.repositorio import RepositorioBanco
from modelos.cuenta import Cuenta
from modelos.excepciones import CuentaNoExiste, ImporteInvalido, TitularInvalido


def convertir_a_centavos(texto) -> int:
    """Convierte '1,000.50' o '$20' a centavos. Solo positivos con hasta 2 decimales."""
    limpio = str(texto).strip().replace("$", "").replace(",", "")
    if not re.fullmatch(r"\d+(\.\d{1,2})?", limpio):
        raise ImporteInvalido("Importe inválido: use un número positivo con hasta 2 decimales.")
    centavos = int(Decimal(limpio) * 100)
    if centavos <= 0:
        raise ImporteInvalido("El importe debe ser mayor a cero.")
    return centavos


def formatear_dinero(centavos: int) -> str:
    return f"${centavos // 100:,}.{centavos % 100:02d}"


class ServicioBancario:
    def __init__(self, repositorio: RepositorioBanco):
        self._repo = repositorio

    def abrir_cuenta(self, titular: str) -> Cuenta:
        titular = (titular or "").strip()
        if len(titular) < 3 or len(titular.split()) < 2:
            raise TitularInvalido("Capture el nombre completo del titular (nombre y apellido).")
        while True:  # reintenta si el número generado ya existe
            numero = "".join(random.choices("0123456789", k=10))
            try:
                self._repo.crear_cuenta(numero, titular)
                return Cuenta(numero, titular, 0)
            except sqlite3.IntegrityError:
                continue

    def buscar_cuenta(self, numero: str) -> Cuenta:
        fila = self._repo.obtener_cuenta((numero or "").strip())
        if fila is None:
            raise CuentaNoExiste("La cuenta indicada no existe.")
        return Cuenta(fila["numero"], fila["titular"], fila["saldo_centavos"])

    def depositar(self, numero: str, importe) -> Cuenta:
        centavos = convertir_a_centavos(importe)
        cuenta = self.buscar_cuenta(numero)
        cuenta.depositar(centavos)
        self._repo.registrar_operacion(numero, "DEPOSITO", centavos, cuenta.saldo_centavos)
        return cuenta

    def retirar(self, numero: str, importe) -> Cuenta:
        centavos = convertir_a_centavos(importe)
        cuenta = self.buscar_cuenta(numero)
        cuenta.retirar(centavos)  # lanza SaldoInsuficiente antes de escribir nada
        self._repo.registrar_operacion(numero, "RETIRO", centavos, cuenta.saldo_centavos)
        return cuenta

    def historial(self, numero: str):
        self.buscar_cuenta(numero)
        return self._repo.listar_movimientos(numero)
