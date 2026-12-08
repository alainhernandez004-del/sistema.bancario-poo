"""Interfaz Tkinter. Solo captura datos y muestra resultados; no contiene reglas."""
import tkinter as tk
from tkinter import messagebox, ttk

from modelos.excepciones import ErrorBancario
from servicios.banco import ServicioBancario, formatear_dinero


class VentanaBanco(tk.Tk):
    def __init__(self, servicio: ServicioBancario):
        super().__init__()
        self.title("Sistema bancario")
        self.geometry("560x560")
        self._servicio = servicio
        self._numero_actual = None
        self._construir()

    def _construir(self) -> None:
        pad = {"padx": 8, "pady": 4}

        apertura = ttk.LabelFrame(self, text="Apertura de cuenta")
        apertura.pack(fill="x", padx=10, pady=6)
        ttk.Label(apertura, text="Titular:").grid(row=0, column=0, **pad)
        self._titular = ttk.Entry(apertura, width=30)
        self._titular.grid(row=0, column=1, **pad)
        ttk.Button(apertura, text="Abrir cuenta", command=self._abrir).grid(row=0, column=2, **pad)

        busqueda = ttk.LabelFrame(self, text="Buscar cuenta")
        busqueda.pack(fill="x", padx=10, pady=6)
        ttk.Label(busqueda, text="No. de cuenta:").grid(row=0, column=0, **pad)
        self._buscar = ttk.Entry(busqueda, width=22)
        self._buscar.grid(row=0, column=1, **pad)
        ttk.Button(busqueda, text="Buscar", command=self._buscar_cuenta).grid(row=0, column=2, **pad)

        activa = ttk.LabelFrame(self, text="Cuenta activa")
        activa.pack(fill="x", padx=10, pady=6)
        self._lbl_cuenta = ttk.Label(activa, text="(ninguna seleccionada)")
        self._lbl_cuenta.pack(anchor="w", **pad)
        self._lbl_saldo = ttk.Label(activa, text="Saldo: —", font=("Segoe UI", 13, "bold"))
        self._lbl_saldo.pack(anchor="w", **pad)

        ops = ttk.LabelFrame(self, text="Operaciones")
        ops.pack(fill="x", padx=10, pady=6)
        ttk.Label(ops, text="Importe:").grid(row=0, column=0, **pad)
        self._importe = ttk.Entry(ops, width=16)
        self._importe.grid(row=0, column=1, **pad)
        ttk.Button(ops, text="Depositar", command=lambda: self._operar("depositar")).grid(row=0, column=2, **pad)
        ttk.Button(ops, text="Retirar", command=lambda: self._operar("retirar")).grid(row=0, column=3, **pad)

        hist = ttk.LabelFrame(self, text="Historial de movimientos")
        hist.pack(fill="both", expand=True, padx=10, pady=6)
        self._tabla = ttk.Treeview(hist, columns=("fecha", "tipo", "importe"), show="headings", height=8)
        for col, texto, ancho in (("fecha", "Fecha", 170), ("tipo", "Tipo", 110), ("importe", "Importe", 130)):
            self._tabla.heading(col, text=texto)
            self._tabla.column(col, width=ancho)
        self._tabla.pack(fill="both", expand=True, padx=6, pady=6)

    # ---- manejadores ----
    def _ejecutar(self, accion) -> None:
        """Ejecuta una acción y traduce los errores a mensajes claros."""
        try:
            accion()
        except ErrorBancario as e:
            messagebox.showerror("No se pudo completar", str(e))
        except Exception as e:  # error inesperado: no cerrar la app
            messagebox.showerror("Error inesperado", f"Ocurrió un error: {e}")

    def _abrir(self) -> None:
        def accion():
            cuenta = self._servicio.abrir_cuenta(self._titular.get())
            self._titular.delete(0, tk.END)
            self._seleccionar(cuenta.numero)
            messagebox.showinfo("Cuenta creada", f"Número de cuenta: {cuenta.numero}\nSaldo inicial: $0.00")
        self._ejecutar(accion)

    def _buscar_cuenta(self) -> None:
        self._ejecutar(lambda: self._seleccionar(self._buscar.get().strip()))

    def _operar(self, tipo: str) -> None:
        def accion():
            if not self._numero_actual:
                messagebox.showwarning("Sin cuenta", "Primero abra o busque una cuenta.")
                return
            getattr(self._servicio, tipo)(self._numero_actual, self._importe.get())
            self._importe.delete(0, tk.END)
            self._refrescar()
            messagebox.showinfo("Operación exitosa", "La operación se registró correctamente.")
        self._ejecutar(accion)

    def _seleccionar(self, numero: str) -> None:
        self._servicio.buscar_cuenta(numero)  # valida que exista
        self._numero_actual = numero
        self._refrescar()

    def _refrescar(self) -> None:
        cuenta = self._servicio.buscar_cuenta(self._numero_actual)
        self._lbl_cuenta.config(text=f"{cuenta.titular} · Cuenta {cuenta.numero}")
        self._lbl_saldo.config(text=f"Saldo: {formatear_dinero(cuenta.saldo_centavos)}")
        self._tabla.delete(*self._tabla.get_children())
        for m in self._servicio.historial(self._numero_actual):
            self._tabla.insert("", tk.END, values=(m["fecha"], m["tipo"], formatear_dinero(m["importe_centavos"])))
