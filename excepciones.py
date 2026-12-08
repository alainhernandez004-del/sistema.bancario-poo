"""Excepciones propias del dominio bancario."""


class ErrorBancario(Exception):
    """Base de todos los errores de negocio (el mensaje es apto para el usuario)."""


class TitularInvalido(ErrorBancario):
    pass


class ImporteInvalido(ErrorBancario):
    pass


class CuentaNoExiste(ErrorBancario):
    pass


class SaldoInsuficiente(ErrorBancario):
    pass
