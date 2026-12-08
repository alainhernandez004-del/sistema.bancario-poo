# Evidencia de pruebas

Automatizadas en `pruebas/test_banco.py`. Salida completa en `pruebas/evidencia_pruebas.txt` (8 pruebas, OK).
Agregue aquí sus capturas de pantalla de la ejecución desde la interfaz (carpeta `pruebas/capturas/`).

| # | Caso | Resultado esperado | Resultado obtenido |
|---|---|---|---|
| 1 | Abrir cuenta | Saldo $0.00 | $0.00 ✅ |
| 2 | Depositar $1,000.00 y retirar $350.00 | Saldo $650.00 | $650.00 ✅ |
| 3 | Retirar $700.00 | Error "Saldo insuficiente"; saldo $650.00 y 2 movimientos | Igual ✅ |
| 4 | Depositar importe inválido (`abc`, `-5`, `0`, `10.999`) | Error; saldo e historial intactos | Igual ✅ |
| 5 | Reiniciar aplicación | Saldo $650.00 y 2 movimientos | Igual ✅ |
| 6 | Retirar exactamente $650.00 | Saldo $0.00 | $0.00 ✅ |
| 7 | Cuenta inexistente | Error "La cuenta indicada no existe" | Igual ✅ |
| 8 | Titular incompleto / números únicos | Error / 50 números distintos | Igual ✅ |
