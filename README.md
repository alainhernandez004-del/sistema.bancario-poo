# Sistema bancario de escritorio (Python + Tkinter + SQLite)

Examen práctico final · Programación Orientada a Objetos. Todos los datos son ficticios.

## Arquitectura
| Capa | Archivo | Responsabilidad |
|---|---|---|
| Interfaz | `ui/ventana.py` | Formularios, botones, mensajes. Sin reglas de negocio. |
| Reglas | `servicios/banco.py` | Valida titular e importes, coordina operaciones. |
| Dominio | `modelos/cuenta.py`, `modelos/excepciones.py` | `Cuenta` encapsula `depositar`/`retirar`. |
| Datos | `db/repositorio.py`, `db/schema.sql` | Consultas parametrizadas y transacciones. |

Flujo: `VentanaBanco → ServicioBancario → Cuenta` y `ServicioBancario → RepositorioBanco → SQLite`.
El saldo se guarda en **centavos enteros** y el saldo + movimiento se escriben en una sola transacción.

## Instalación y ejecución desde cero
1. Instale **Python 3.9 o superior** (https://www.python.org). En Windows y macOS ya incluye Tkinter.
   En Linux (Debian/Ubuntu): `sudo apt install python3-tk`.
2. Clone el repositorio: `git clone <URL_DEL_REPOSITORIO>` y entre a la carpeta: `cd banco`.
3. No requiere instalar paquetes externos (solo librería estándar).
4. Ejecute la aplicación: `python main.py` (en macOS/Linux: `python3 main.py`).
   La base `banco.db` se crea sola la primera vez con `db/schema.sql`.
5. Ejecute las pruebas: `python -m unittest -v`.

## Estructura
```
main.py  db/  modelos/  servicios/  ui/  pruebas/  README.md  MANUAL_USUARIO.md  PRUEBAS.md
```
