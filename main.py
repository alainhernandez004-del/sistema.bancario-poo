"""Punto de entrada: ensambla repositorio, servicio e interfaz."""
import os

from db.repositorio import RepositorioBanco
from servicios.banco import ServicioBancario
from ui.ventana import VentanaBanco

RUTA_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "banco.db")

if __name__ == "__main__":
    repo = RepositorioBanco(RUTA_DB)
    try:
        VentanaBanco(ServicioBancario(repo)).mainloop()
    finally:
        repo.cerrar()
