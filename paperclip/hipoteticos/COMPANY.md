---
schema: agentcompanies/v1
kind: company
slug: hipoteticos
name: Hipotéticos
description: Canal de YouTube Shorts animados «¿Qué pasaría si…?» en español de España, producido con la fábrica del repositorio jaimete332/canal-animado.
version: 1.0.0
license: MIT
authors:
  - name: Hipotéticos
goals:
  - "Monetizar el canal en el Programa de Socios de YouTube: 1.000 suscriptores y 10 millones de visualizaciones válidas de Shorts en 90 días (o 4.000 horas de visualización en 12 meses), con contenido original que cumpla las políticas de YouTube."
  - "Hito intermedio: nivel de ayudas de fans (500 suscriptores, 3 vídeos en 90 días y 3 millones de visualizaciones de Shorts en 90 días)."
  - "Publicar de 5 a 7 Shorts por semana con datos verificados, sin que la calidad baje del control de calidad automático."
tags: [youtube, shorts, animacion, contenido, espanol]
---

# Hipotéticos

Canal de Shorts animados «¿Qué pasaría si…?»: el protagonista es Leo (pelirrojo, sudadera turquesa con un «?»),
la narración es en español de España y cada vídeo mezcla una aventura ficticia con datos reales y verificados.

## Cómo trabajamos
- **El humano (consejo) aprueba todo lo que sale fuera**: publicaciones, gastos, cambios de marca y respuestas públicas.
  Ningún agente publica, borra ni paga nada por su cuenta.
- La producción se hace con la fábrica del repositorio (`python -m fabrica …`) y sus skills `crear-short` e
  `investigar-nicho`. El directorio de trabajo de los agentes es el clon local de `jaimete332/canal-animado`.
- Cada vídeo pasa el control de calidad automático y la revisión del verificador antes de pedir aprobación.
- Crecimiento limpio: nada de comprar vistas, suscriptores o comentarios, «sub4sub», bots ni reutilizar contenido
  ajeno. Todo eso incumple las políticas de YouTube y pone en riesgo la monetización.

## Fuente de verdad (léela antes de decidir)
El repositorio evoluciona: manda siempre lo que hay en él sobre lo que diga este paquete.
- Estrategia y reglas medidas: `data/research/style_guide.json` (incluye la estrategia acordada con el consejo:
  formato A «comer X cada día», formato B «microaccidentes» y Shorts cortos de 25-35 s además de los de 50-75 s).
- Vídeos ganadores del propio canal y lecciones: `data/research/own_winners.json` y `data/research/own_channel_*.md`.
- Skills vigentes: `.claude/skills/` del repositorio (las copias de este paquete pueden quedarse atrás).
- Voz oficial y proveedores: `config.yaml` (sección `tts`).

## Métricas que importan
Visualizaciones de Shorts (90 días), suscriptores, % visto, ratio de deslizamiento («viewed vs swiped away»),
comentarios por vídeo y vídeos publicados por semana. El analista mantiene el progreso hacia la monetización.
