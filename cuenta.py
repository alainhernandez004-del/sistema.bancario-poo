"""Entidad Cuenta: encapsula el saldo y las reglas de depósito/retiro."""
from modelos.excepciones import ImporteInvalido, SaldoInsuficiente


class Cuenta:
    """Cuenta bancaria. El saldo se maneja en centavos enteros (sin errores de float)."""

    def __init__(self, numero: str, titular: str, saldo_centavos: int = 0):
        self._numero = numero
        self._titular = titular
        self._saldo_centavos = saldo_centavos

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def titular(self) -> str:
        return self._titular

    @property
    def saldo_centavos(self) -> int:
        return self._saldo_centavos

    def depositar(self, centavos: int) -> None:
        """Suma el importe al saldo. Lanza ImporteInvalido si no es positivo."""
        if centavos <= 0:
            raise ImporteInvalido("El importe debe ser mayor a cero.")
        self._saldo_centavos += centavos

    def retirar(self, centavos: int) -> None:
        """Resta el importe. Lanza SaldoInsuficiente si excede el saldo disponible."""
        if centavos <= 0:
            raise ImporteInvalido("El importe debe ser mayor a cero.")
        if centavos > self._saldo_centavos:
            raise SaldoInsuficiente("Saldo insuficiente para realizar el retiro.")
        self._saldo_centavos -= centavos
