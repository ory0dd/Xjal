# Producción: pipeline de *Capas*

Sigue el flujo del skill `video-papel-codigo`. Solo la voz cuesta créditos; todo lo demás es código.

## 0. Antes de empezar

- [ ] Aprobar `guion.md` (texto de voz y escenas).
- [ ] Reunir referencias en `direccion-arte.md`.
- [ ] Confirmar que la voz es la de siempre (ya reutilizada en otras versiones) o elegir una nueva.

## 1. Voz (con confirmación)

1. Si ya existe una voz de otro video, descargarla a `/home/user/what-if/xjal-papel/voice.mp3`.
2. Si no existe, cotizar ElevenLabs v4 (preset `/content-factory/references/what-if-voiceover`) y **esperar confirmación** antes de generar.
3. Nunca regenerar sin pedido explícito.

## 2. Tiempos

1. Transcribir con faster-whisper (`small`, `int8`, `word_timestamps=True`, `language="es"`).
2. Verificar que cada frase caiga dentro del tramo de `cortes.json`. Si una frase se pasa, ajustar el guion o la duración de la escena antes de construir.

## 3. Construcción

Carpeta: `/home/user/what-if/xjal-papel/pc/`

| Archivo | Contenido |
|---|---|
| `lib.js` | Generadores de paths: `blob`, `torn`, `flower`, `petal`, `star`, `sine`, `spiralPts`, `smoothOpen`, `rays` |
| `comps.jsx` | `TornLayers`, `Tunnel`, `Glow`, `Cam` |
| `scenes1.jsx` | Escenas 1–4 |
| `scenes2.jsx` | Escenas 5–8 |
| `edit.jsx` | Ensamble con `cortes.json`, transiciones, grano, voz |

Después del primer build: `higgsedit fonts add . "Montserrat:800"` solo si hay texto en pantalla (en este corto no hay, por las reglas).

## 4. Revisión

1. Render de un cuadro por escena: `higgsedit frame . <t> --out`.
2. Mosaico con ffmpeg: `tile=6x3`.
3. Revisar con `image_paths`. Corregir y repetir hasta que cada escena cumpla la dirección de arte.

Checklist de revisión:
- [ ] Cada escena tiene 10 o más capas y movimiento constante.
- [ ] La progresión de color (cálido → frío → cielo) se nota.
- [ ] El corte seco de la escena 6 funciona.
- [ ] La capa final de la escena 8 es blanca y dura un instante.
- [ ] Ninguna animación termina después de la duración de su escena.

## 5. Render

- Comando: `higgsedit render . --bitrate 12M --out renders/final.mp4` con `sandbox_exec`, `size: "xl"`, `background: true`.
- Tiempo esperado: 3–4 minutos para 48 s.
- Polling con llamadas cortas (`sleep` de 60 s como máximo dentro del comando).

## 6. Entrega

1. `media_upload` del archivo final.
2. Normalizar a −14 LUFS (`volume=<-14 - medido>dB`) y PUT en el mismo comando.
3. `media_confirm`.
4. `show_result` con `action: content_factory_video`.
5. Compartir el enlace directo de CloudFront.

## Reglas de costo

- Cotizar antes de cualquier generación con créditos (`estimate_*`).
- Esperar confirmación explícita.
- Registrar en este archivo cuántos créditos se gastaron por versión.

| Versión | Fecha | Créditos gastados | Notas |
|---|---|---|---|
| Piloto | — | 0 (voz pendiente) | — |
