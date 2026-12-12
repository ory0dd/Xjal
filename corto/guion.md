# Guion: *Capas* (48 s)

Cada escena es un corte. Los tiempos están en `cortes.json`. La voz es un borrador: no se genera hasta aprobar el texto y confirmar el costo en créditos.

## Guion de voz

| # | Tiempo | Texto (voz en off) |
|---|---|---|
| 1 | 0.0–6.0 | Hay una ciudad que nadie ha visto. Sus colinas son de papel y se despiertan con el sol. |
| 2 | 6.0–12.0 | Dentro vive una mujer que, cada mañana, dobla flores con las cartas que nunca envió. |
| 3 | 12.0–18.0 | Cada capa de la ciudad es algo que no dijo. |
| 4 | 18.0–25.0 | Algunas son hermosas. Otras pesan más de lo que parece. |
| 5 | 25.0–32.0 | La carta más antigua sigue cerrada. Nunca llegó a nadie. |
| 6 | 32.0–39.0 | Al abrirla, la ciudad se vuelve océano. |
| 7 | 39.0–44.0 | Y el océano, cielo. |
| 8 | 44.0–48.0 | Doblar también es soltar. La última capa queda en blanco. |

Total de texto: unas 95–105 palabras, a ritmo pausado (≈ 2.1 palabras por segundo). Revisar que cada frase quepa en su tramo antes de generar voz.

## Guion visual

| # | Tiempo | Qué se ve | Movimiento | Capas principales |
|---|---|---|---|---|
| 1 | 0.0–6.0 | Amanecer sobre colinas de papel. El sol sale detrás de la capa más lejana. | Las colinas respiran (morph lento). Paralaje de nubes. | 10–12 capas de colinas; sol con halo |
| 2 | 6.0–12.0 | Silueta de una mujer sentada frente a una mesa de papel. Dobla una flor. | Sus manos se mueven en loop corto; la flor crece en pasos. | Figura, mesa, flores en proceso |
| 3 | 12.0–18.0 | Las capas de la ciudad se separan al fondo, como hojas de un libro. | Cámara avanza con paralaje; cada capa se desliza a distinta velocidad. | TornLayers (12–15 capas) |
| 4 | 18.0–25.0 | Capas claras con flores y mariposas; luego las capas se oscurecen y se ven más densas. | Ramp de color de cálido a frío; las mariposas se detienen. | Pétalos, sombras, bordes rasgados |
| 5 | 25.0–32.0 | Un sobre de papel en primer plano. El sello se abre con un pliegue. | Cámara se acerca al sobre; las ondas del papel se mueven. | Sobre, sello, ondas (`sine`) |
| 6 | 32.0–39.0 | **Corte seco.** Las colinas se transforman en olas de océano. | Morph de colinas a olas (mismo número de comandos). Cámara baja. | Olas, espuma, reflejo del sol |
| 7 | 39.0–44.0 | El océano se abre hacia arriba: nubes, luego estrellas. | Rotación lenta; espirales de estrellas (`spiralPts`). | Estrellas, cielo degradado, Glow |
| 8 | 44.0–48.0 | Ella dobla un barco y lo suelta sobre el cielo. La última capa es blanca. | Barco sigue una trayectoria curva. Fundido a blanco en el último segundo. | Barco de papel, capa blanca final |

## Notas de dirección

- El cambio de color en la escena 4 es la progresión: cálido (hermoso) → frío (pesa).
- La escena 6 es el único corte seco. El resto usa fundido de 0.3 s.
- En la escena 8, el blanco final debe durar un instante antes de que termine el video.
