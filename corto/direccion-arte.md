# Dirección de arte: *Capas*

## Paleta

| Progresión | Escenas | Colores (hex) |
|---|---|---|
| Amanecer cálido (hermoso) | 1–4 | `#F6D7B0`, `#E9A86B`, `#C96F4A`, `#7A3E2E` |
| Capas que pesan (frío) | 4–5 | `#8FA6B8`, `#4E6478`, `#25364A` |
| Océano | 6 | `#1F5C74`, `#3A8FA3`, `#A8DCE0` |
| Cielo | 7–8 | `#0E1B33`, `#2B3F6B`, `#F3E9D2` (estrellas y capa final) |

La capa final de la escena 8 es `#FFFFFF` con grano: el único blanco puro del corto.

## Reglas de estilo

- **Capas**: 10–15 por escena. Cada capa con su propio borde rasgado (`torn`) y sombra `{x:0, y:10, blur:24, color:"#000000A0"}`.
- **Luz**: una sola fuente por escena. Halo con `Glow` (rect del tamaño del brillo, radial que termina en ~0.7).
- **Textura**: grano de película como rect `#808080` con `blendMode="overlay"` encima de todo. Sin sepia ni viñeta.
- **Movimiento**: siempre hay algo en movimiento (respiración, paralaje o trayectoria). Nada queda estático más de 1 s.
- **Sin**: fotorrealismo, caras con detalle fotográfico, texturas fotográficas. La mujer es silueta con rasgos mínimos.

## Piezas clave

| Pieza | Escena | Función |
|---|---|---|
| Colinas (`blob` + `morphTo`) | 1, 6 | Respiran y se transforman en olas |
| Flores (`flower`, `petal`) | 2, 4 | Crecen en pasos; los pétalos tienen media hoja oscura para dar volumen |
| TornLayers / Tunnel | 3 | Capas que se separan con paralaje |
| Sobre y sello (`sine`) | 5 | Ondas en el papel; el sello se abre |
| Olas (`sine` con `phase` distinto) | 6 | Olas con espuma |
| Estrellas (`star`, `spiralPts` + `smoothOpen`) | 7 | Espirales de estrellas |
| Barco de papel (path con pliegues) | 8 | Trayectoria curva hacia el cielo |

## Referencias a reunir

Antes de construir, reunir **una imagen de referencia por escena** (o 3–4 de estilo general):

1. Papel recortado en capas (look de cine de papel).
2. Mar de noche con reflejos de luna.
3. Cielo estrellado con capas de nubes de papel.
4. Un barco de papel sobre agua oscura.

Guardar las referencias en `corto/referencias/` (no se suben al repo si son de terceros con licencia restringida; anotar fuente y licencia en `corto/referencias/FUENTES.md`).
