# Monetizar la app de portafolio de inversiones

Subapartado para pasar de "app que funciona" a "app que genera ingresos".

> Estado: **planeación**. Nada se ha cobrado, publicado ni contratado. Las cifras son supuestos para validar.

## 1. Qué se ve en la captura

La captura muestra una app local (`127.0.0.1:8000`) llamada **Mi Portafolio de Inversiones**, con:

- Resumen de valor, rendimiento y alfa frente a índices.
- Gráfica de rendimiento ponderado en el tiempo (TWR) contra S&P 500, NASDAQ, Dow Jones, Russell 2000, QQQ, IPC, Bitcoin y KKR.
- Pestañas de **Posiciones** y **Movimientos** (compras, ventas, dividendos, depósitos).
- Botón de **Registrar operación**, selector de moneda (USD) y fuente de precios (Yahoo).
- Pruebas de backend (`test_portfolio.py`) y build de frontend (`tsc -b && vite build`).

El código de esa app **no está en este repositorio**. Por eso este apartado describe la idea de negocio y no cambia la app. Para trabajar sobre el código hace falta agregarlo al repo o darme acceso.

## 2. Sobre Gemini Antigravity

El post sugiere usar Gemini Antigravity para crear herramientas. Antigravity es un entorno de desarrollo con agentes de IA: el agente escribe código, ejecuta pruebas y corrige errores. Sirve para **construir más rápido**, pero no genera dinero por sí mismo.

- El ingreso viene de **usuarios que pagan por un problema resuelto**. La herramienta solo acelera el trabajo.
- Verifica en la página oficial de Google los precios, límites y términos vigentes antes de depender de ella.

## 3. Opciones de ingreso

| Opción | Qué es | Ventaja | Riesgo principal |
|---|---|---|---|
| **A. Suscripción Pro** (freemium) | Gratis: registro básico. Pago: exportaciones, alertas, más de N posiciones, comparativas extra, historial completo. | Ingreso recurrente y simple de explicar. | Hay que dar valor suficiente para que la gente siga pagando. |
| **B. Importación de estados de cuenta** | Leer estados de cuenta de brokers mexicanos (GBM, Cetes Directo, Kuspit, etc.) para no capturar a mano. | Es lo que más se pagaría: ahorra horas y es difícil de copiar. | Cada formato de broker es trabajo aparte y los estados de cuenta contienen datos sensibles. |
| **C. Panel para asesores independientes** | Ver varios clientes desde una cuenta, con reportes en PDF con su marca. | Clientes de mayor valor. | Si el asesor da recomendaciones, entra en regulación de asesoría (ver sección 4). |
| **D. Afiliados** | Enlace a brokers o cuentas de inversión con recomendación de la app. | Sin cobrarle al usuario. | Debe anunciarse como publicidad o enlace de afiliado. Ingreso bajo al inicio. |
| **E. Licencia o marca blanca** | Vender la app a un despacho o educador financiero. | Un solo cliente grande puede pagar mucho. | Requiere soporte y contrato desde el inicio. |

**Recomendación para arrancar:** A + B. La suscripción es la forma más directa de cobrar y la importación de estados de cuenta es la función que justifica pagar. Antes de construir B, valida con usuarios reales que la quieren.

## 4. Riesgos que hay que resolver antes de cobrar

1. **Asesoría de inversiones (México).** Una herramienta que solo registra, mide y compara no es asesoría. En cuanto diga qué comprar o vender, o cobre por recomendaciones, puede requerir autorización de la CNBV. Revisa esto con un abogado especializado antes de lanzar.
2. **Lo que se promete en la publicidad.** Mostrar "+329 %" o "+236 pp de alfa" como resultado de tu propio portafolio puede leerse como promesa de rendimiento. Usa datos de ejemplo, marca el resultado como histórico y agrega la leyenda de que los rendimientos pasados no garantizan resultados futuros.
3. **Datos de precios.** Yahoo Finance (y librerías como `yfinance`) no está pensado para uso comercial. Antes de cobrar, usa un proveedor con licencia comercial clara y revisa sus términos.
4. **Datos personales y financieros.** Aplica la LFPDPPP: aviso de privacidad, consentimiento, cifrado de datos y ningún uso de datos de usuarios sin permiso. No guardes contraseñas de brokers.
5. **Exactitud del cálculo.** Si cobras, cualquier error en TWR, alfa o drawdown se vuelve reclamo. Las pruebas de `test_portfolio.py` deben cubrir casos con depósitos, retiros y dividendos.
6. **Dependencia de una sola persona.** Si la app solo corre en tu máquina (`127.0.0.1`), no hay producto vendible todavía. Hace falta hosting, base de datos y cuentas de usuario.

## 5. Qué falta para empezar a cobrar

- [ ] Agregar el código de la app a este repo (o darme acceso al repositorio donde vive).
- [ ] Elegir **una** opción de ingreso (recomendación: A + B).
- [ ] Definir el usuario objetivo (inversionista principiante, quien ya invierte en Cetes/fondos, asesor independiente).
- [ ] Elegir proveedor de precios con licencia comercial.
- [ ] Revisar el tema de asesoría con un abogado antes del lanzamiento.
- [ ] Ejecutar el plan de 30 días en `plan-30-dias.md`.
