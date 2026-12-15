# Trading automatizado: qué es, qué esperar y qué aprender primero

Apartado de estudio para entender si y cómo automatizar operaciones de inversión.

> Estado: **investigación y aprendizaje**. Nada se ha conectado a un broker ni se ha operado con dinero. No es asesoría de inversión.

## 1. La verdad primero

- **La mayoría de quienes operan por su cuenta pierden dinero**, con o sin bot. Un bot no cambia eso: solo ejecuta más rápido las mismas decisiones, buenas o malas.
- **Nadie puede garantizar ganancias mensuales.** Quien lo promete (cursos, "señales", bots en venta) suele ganar vendiendo el sistema, no operando con él.
- Un rendimiento **consistente y modesto** ya es un resultado excelente. Cualquier promesa de ganancias altas y constantes es una señal de alerta.
- El objetivo realista de este apartado es **aprender a probar una idea sin arriesgar dinero**. Si la idea sobrevive a esa prueba, después se decide si conviene usar capital.

## 2. Tipos de estrategias automatizables

| Estrategia | Idea | Dificultad | Riesgo principal |
|---|---|---|---|
| **Compra periódica automática (DCA)** | Invertir una cantidad fija cada semana o mes. | Baja | No es trading; depende del mercado. |
| **Seguimiento de tendencia** | Comprar cuando el precio sube sobre su media móvil y salir cuando baja. | Media | Muchas señales falsas en mercados laterales. |
| **Reversión a la media** | Comprar caídas fuertes esperando rebote. | Media | Una caída puede seguir y destruir la cuenta. |
| **Rejilla (grid)** | Órdenes de compra y venta escalonadas en un rango de precio. | Media | Si el precio sale del rango, acumula pérdidas. |
| **Basada en noticias o IA** | Reaccionar a texto o sentimiento. | Alta | Casi siempre se sobreajusta y falla fuera de la prueba. |
| **Arbitraje y alta frecuencia** | Explotar diferencias de precio de milisegundos. | Muy alta | Requiere infraestructura que un particular no tiene. |

**Punto de partida sensato:** DCA y una estrategia simple de tendencia, probadas en papel antes de usar dinero.

## 3. Conceptos que hay que dominar

1. **Costos reales:** comisiones, spread (diferencia entre compra y venta) y deslizamiento (*slippage*). Una estrategia que gana 0.1 % por operación puede perder con costos.
2. **Sesgo de sobreajuste (*overfitting*):** una estrategia que se ve perfecta en datos pasados casi siempre falla en datos nuevos. Hay que separar datos de prueba y de validación.
3. **Sesgo de anticipación (*look-ahead bias*):** usar información que no existía en el momento de la operación. Es el error más común en backtests.
4. **Sesgo de supervivencia:** probar solo con empresas o monedas que sobrevivieron, ignorando las que quebraron.
5. **Gestión de riesgo:** arriesgar un porcentaje pequeño del capital por operación (por ejemplo 1 %), usar stop-loss y definir un límite de pérdida diaria o mensual.
6. **Tamaño de posición:** más importante que la estrategia en sí.
7. **Drawdown:** la caída máxima desde un pico. Hay que saber si puedes soportar, por ejemplo, un -30 % sin vender en pánico.

## 4. Stack técnico básico

- **Lenguaje:** Python (pandas, numpy).
- **Datos históricos:** un proveedor con licencia clara. Revisa sus términos antes de usarlo para algo comercial.
- **Backtesting:** `backtrader` o `vectorbt` para empezar.
- **Ejecución:** solo cuando una estrategia pase las pruebas. Requiere API del broker o exchange.
- **Operación en vivo:** logs de cada orden, alertas de error y un botón de apagado (*kill switch*).

## 5. Dónde se puede operar (verificar antes)

- **Acciones y ETFs:** revisa si el broker ofrece API y si acepta residentes de México. Muchos no ofrecen API.
- **Cripto:** los exchanges suelen tener API, pero revisa disponibilidad para México, comisiones y términos. La cripto es volátil y tiene riesgo alto de pérdida.
- **Impuestos:** las ganancias por venta de acciones y cripto pueden tener efectos fiscales en México. Consulta con tu contador.

## 6. Límites legales en México

- **Operar tu propio dinero** con un bot es, en general, válido. Verifica las reglas de tu broker.
- **Operar dinero de otras personas** (administrar recursos de terceros) o darles recomendaciones pagadas puede requerir autorización de la CNBV. No lo hagas sin asesoría legal.
- **Vender el bot o señales** a terceros, o prometer rendimientos, entra en el mismo tema de publicidad y asesoría que se describe en `monetizacion-app/README.md`.

## 7. Ruta de aprendizaje (orden recomendado)

| Fase | Duración | Qué haces | Criterio para avanzar |
|---|---|---|---|
| **0. Fundamentos** | 2 semanas | Entender acciones, ETFs, velas, órdenes, comisiones e impuestos. | Explicar con tus palabras qué es un stop-loss y cuánto cuesta cada operación. |
| **1. Backtest** | 3–4 semanas | Programar una estrategia simple con datos históricos y probarla con datos que no usaste para ajustarla. | Resultados positivos después de costos en datos nuevos. |
| **2. Paper trading** | Mínimo 3 meses | Correr la estrategia con dinero simulado, en vivo, sin ejecutar órdenes reales. | Resultados parecidos al backtest, sin errores operativos. |
| **3. Capital pequeño** | Decidido por ti | Usar solo dinero que puedas perder por completo. | Seguir reglas sin intervenir a mano durante 3 meses. |

**Regla de oro:** si una fase no cumple su criterio, se regresa a la anterior. No se pasa de fase por impaciencia.

## 8. Lo que necesito saber de ti para afinarlo

- ¿Qué quieres operar: acciones, ETFs, cripto o divisas?
- ¿Cuánto tiempo a la semana puedes dedicarle?
- ¿Qué tanto dinero podrías perder sin afectar tus gastos?
- ¿Cuánta experiencia tienes programando en Python?
- ¿Qué enfoque tienes en mente? (Tu idea, aunque sea vaga, es el punto de partida.)

## 9. Checklist antes de usar dinero real

- [ ] Estrategia escrita con reglas exactas de entrada, salida y tamaño de posición.
- [ ] Backtest con costos y datos fuera de muestra.
- [ ] Paper trading de al menos 3 meses.
- [ ] Límite de pérdida diaria y botón de apagado.
- [ ] Revisión fiscal con contador.
- [ ] Capital que puedes perder sin cambiar tu vida.

## 10. Plan con 500 pesos al mes y 2 horas a la semana

Punto de partida realista. Antes de automatizar compras y ventas, hay que medir si la regla gana después de costos.

- **Aportación:** 500 MXN al mes. Son 6,000 MXN al año. Con este monto, **la comisión por operación pesa mucho**: una comisión fija de 20 MXN equivale a 4 % de cada aportación.
- **Tiempo:** máximo 2 horas a la semana: 1 hora para estudiar o programar y 1 hora para revisar resultados.
- **Lo que hay que verificar antes de cualquier compra:** comisiones exactas del broker, si permite comprar fracciones de acción o ETF con montos pequeños, y si ofrece API para residentes de México.

### Cómo usar el simulador

El archivo `simulador.py` compara dos reglas con los mismos 500 MXN mensuales:

1. **DCA:** compra con todo el efectivo al inicio de cada mes y nunca vende.
2. **Cruce de medias:** invertido solo cuando la media de 20 días está arriba de la de 60 días; si no, en efectivo.

```bash
# Con un CSV de precios de cierre (columnas: date,close)
python3 trading-bot/simulador.py --csv precios.csv --aporte 500 --comision 0.0025 --minimo 0

# Ver el funcionamiento con datos sinteticos (no dicen nada del mercado real)
python3 trading-bot/simulador.py --demo
```

El simulador **no envía órdenes ni se conecta a ningún broker**. Solo calcula qué habría pasado.

### Lo que el simulador no modela todavía

- Impuestos sobre ganancias.
- Diferencias entre precio de compra y precio de venta (spread) más allá de la comisión.
- Días sin liquidez o cierres de mercado.
- Dividendos.

### Criterio para pasar a algo real

- La regla gana más que DCA **después de costos**, en datos que no usaste para elegir las medias.
- Lo mismo se repite en al menos 3 meses de paper trading.
- Si no cumple, DCA simple sigue siendo la opción más sencilla y con menos riesgo de error.
