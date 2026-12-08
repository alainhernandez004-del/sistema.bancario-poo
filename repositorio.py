"""Acceso a datos (SQLite). No contiene reglas bancarias."""
import os
import sqlite3

RUTA_SCHEMA = os.path.join(os.path.dirname(__file__), "schema.sql")


class RepositorioBanco:
    def __init__(self, ruta_db: str):
        self._conn = sqlite3.connect(ruta_db)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA foreign_keys = ON")
        self._inicializar()

    def _inicializar(self) -> None:
        with open(RUTA_SCHEMA, encoding="utf-8") as f:
            self._conn.executescript(f.read())

    def cerrar(self) -> None:
        self._conn.close()

    def crear_cuenta(self, numero: str, titular: str) -> None:
        """Inserta una cuenta con saldo 0. Lanza sqlite3.IntegrityError si el número existe."""
        with self._conn:
            self._conn.execute(
                "INSERT INTO cuentas (numero, titular, saldo_centavos) VALUES (?, ?, 0)",
                (numero, titular),
            )

    def obtener_cuenta(self, numero: str):
        return self._conn.execute(
            "SELECT numero, titular, saldo_centavos FROM cuentas WHERE numero = ?",
            (numero,),
        ).fetchone()

    def registrar_operacion(self, numero: str, tipo: str, centavos: int, nuevo_saldo: int) -> None:
        """Actualiza el saldo e inserta el movimiento en UNA sola transacción."""
        with self._conn:  # commit al salir; rollback automático si hay excepción
            self._conn.execute(
                "UPDATE cuentas SET saldo_centavos = ? WHERE numero = ?",
                (nuevo_saldo, numero),
            )
            self._conn.execute(
                "INSERT INTO movimientos (numero_cuenta, tipo, importe_centavos, fecha) "
                "VALUES (?, ?, ?, datetime('now', 'localtime'))",
                (numero, tipo, centavos),
            )

    def listar_movimientos(self, numero: str):
        return self._conn.execute(
            "SELECT fecha, tipo, importe_centavos FROM movimientos "
            "WHERE numero_cuenta = ? ORDER BY id DESC",
            (numero,),
        ).fetchall()
