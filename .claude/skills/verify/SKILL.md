---
name: verify
description: Revisar que los documentos y tiempos de Xjal coincidan entre sí antes de decir que un cambio está listo.
---

# Verificar Xjal
1. Tiempos del corto, sin huecos ni encimes:
   `python3 -c "import json;d=json.load(open('corto/cortes.json'));e=d['escenas'];assert e[0]['inicio']==0 and e[-1]['fin']==d['duracion_total_s'] and all(a['fin']==b['inicio'] for a,b in zip(e,e[1:]));print('ok')"`
2. El texto de `voz` en `cortes.json` es el mismo que en `corto/guion.md`.
3. Precios y nombres coinciden entre `productos.md`, el calendario y el acuerdo.
4. Lo que diga "aprobado" lo aprobó Ory; si no, márcalo como propuesta.
