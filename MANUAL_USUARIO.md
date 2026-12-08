# Manual de usuario

1. **Abrir una cuenta**: escriba el nombre completo del titular (nombre y apellido) y pulse *Abrir cuenta*.
   Se muestra el número de cuenta (10 dígitos); el saldo inicia en $0.00. **Anótelo**.
2. **Buscar una cuenta**: escriba el número en *Buscar cuenta* y pulse *Buscar*. Se muestran titular, saldo e historial.
3. **Depositar**: con una cuenta activa, escriba el importe (ej. `1000` o `1000.50`) y pulse *Depositar*.
4. **Retirar**: escriba el importe y pulse *Retirar*. Puede retirar hasta el saldo disponible completo.
5. **Historial**: la tabla inferior lista fecha, tipo e importe de cada movimiento (el más reciente primero).

## Mensajes de error
| Mensaje | Causa |
|---|---|
| Importe inválido… | Texto, negativo, cero o más de 2 decimales. |
| Saldo insuficiente… | El retiro excede el saldo. El saldo no cambia. |
| La cuenta indicada no existe. | Número de cuenta incorrecto. |
| Capture el nombre completo… | Titular vacío o incompleto. |

Los datos se guardan en `banco.db` y siguen disponibles al cerrar y volver a abrir la aplicación.
