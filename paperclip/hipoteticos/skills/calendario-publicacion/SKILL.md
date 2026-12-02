---
name: calendario-publicacion
description: Planifica y mantiene el calendario de publicación del canal (YouTube Shorts y versiones para TikTok/Reels), prepara cada publicación para la aprobación humana y registra lo publicado. Úsala al organizar la semana o al preparar un vídeo para salir.
---

# Calendario de publicación

## Archivo de calendario
Mantén `data/calendario.md` en el repositorio con una tabla:

| Fecha | Hora | Plataforma | Vídeo (slug) | Estado | Aprobado por | Enlace |
|---|---|---|---|---|---|---|

Estados: `idea` → `guion` → `verificado` → `renderizado` → `pendiente de aprobación` → `aprobado` → `publicado`.

## Reglas
- Cadencia objetivo: 1 Short al día (mínimo 5 por semana). Con colchón de 3 vídeos listos.
- Horas iniciales (ajustar con las métricas del analista): 13:00-14:00 y 19:00-21:00 (hora de España).
- Alterna temas (espacio, cuerpo, historia, supervivencia…); nunca 3 seguidos del mismo.
- Los vídeos ya listos en `samples/` entran primero en el calendario.

## Preparar una publicación
1. Comprueba que `samples/<slug>/` tiene `final.mp4`, miniatura y `PUBLICAR.md`, y que el control de calidad está aprobado.
2. Pide aprobación al consejo en la tarea, con fecha, hora, título y miniatura.
3. Tras la aprobación humana: `python -m fabrica approve <slug>`; la subida (`python -m fabrica upload <slug>` o desde
   la app) la hace o autoriza el humano. Fija el comentario en YouTube Studio.
4. Para TikTok/Reels: texto adaptado (sin `#shorts`), mismos hashtags temáticos; el humano lo publica.
5. Marca la fila como `publicado` con el enlace.
