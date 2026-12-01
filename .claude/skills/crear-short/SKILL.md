---
name: crear-short
description: Crea un YouTube Short animado del canal «Hipotéticos» de principio a fin con la fábrica del repositorio — guion «¿qué pasaría si…?» con datos y fuentes, dirección visual en el DSL del motor, voz, render, control de calidad, miniatura, título, descripción y etiquetas. Úsala cuando el usuario pida uno o varios vídeos nuevos, un anuncio o regenerar una escena.
---

# Crear un Short con la fábrica

## 0 · Antes de escribir
1. Lee la guía del nicho: `data/research/style_guide.json` (la mantiene la skill `investigar-nicho`).
   Si tiene más de 30 días o no existe, propón actualizarla. Las reglas marcadas **«(propio…)»** salen de los
   Shorts que mejor han funcionado en ESTE canal y pesan más que las de la competencia: premisa universal, giro a
   un caso real con nombre y año, humor seco, cierre con postura. Sigue la fórmula en 2 de cada 3 Shorts y prueba
   algo distinto en el tercero. Si no hay ganadores registrados, pregunta cuáles han ido mejor
   (`python -m fabrica research --winner <slug> ...`).
   Lee también `estrategia` en esa guía (objetivo y formatos vigentes). Tanda estándar: Short A (comer X cada día)
   + Short B (micro-accidente del cuerpo) de 50-60 s + 1 **Short corto de 25-35 s** (8-9 escenas, 70-95 palabras,
   `target_seconds` [22, 38], un único dato visual con número en pantalla, cierre en bucle).
2. Elige la idea: `python -m fabrica ideas` (puntúa y descarta duplicados del registro `data/registry.sqlite`).
3. Mira el catálogo del motor para saber qué se puede dibujar:
   `python -c "from fabrica.script.writer import catalog; print(catalog())"`.
   Si el tema necesita escenarios u objetos que no existen, créalos en `fabrica/visuals/world*.py`
   (funciones puras de `t`, registradas en `BACKGROUNDS` / `PROPS`) y pruébalos con un render rápido.

## 1 · Guion (`scripts/story_<tema>.py` → `stories/<slug>.json`)
Usa `scripts/storykit.py` (ver `scripts/story_luna.py` como ejemplo). Estructura obligatoria:
- **hook** (≤ 3 s): segunda persona, la situación ya ocurriendo, título-pregunta en pantalla.
- **setup** (3-15 s), **development** (15-40 s), **climax** (40-55 s), **ending**: giro + pregunta
  «… Te leo en comentarios.»
- 13-17 escenas de 2-4,5 s (8-14 palabras), 150-175 palabras (≈ 55-70 s con la voz local de Mario a ritmo natural (≈ 3,4 palabras/s; si sale más lenta que antes ajusta `tts.voicestudio.speed`); ajusta `target_seconds` del vídeo a [50, 75]),
  o lo que indique la guía del nicho.
- Números escritos con palabras en la narración; las cifras con dígitos, en overlays.
- **Cada dato real en `claims` con su fuente**; lo imaginario como `fiction` (overlay «FICCIÓN» o
  «imagina…»); las hipótesis científicas con overlay `fiction` + `label: "HIPÓTESIS"`.
- Sincroniza props, overlays y efectos con `at_word` (índice de palabra de la escena).
- Metadatos: `title` (≤ 60 caracteres, empieza por «¿Qué pasaría si…»), `description` (gancho,
  datos reales, aviso de ficción, fuentes, pregunta, hashtags), `tags`, `pinned_comment`, `thumbnail`
  (escena, líneas de texto, etiqueta).
- Nombres extranjeros difíciles: añádelos a `tts.lexicon` en `config.yaml`.

## 2 · Voz: VoiceStudio local (MOSS-TTS-Nano) — gratis y sin créditos
Orden del usuario (2026-12-01): la voz de los vídeos nuevos sale de **VoiceStudio** (motor MOSS-TTS-Nano, Apache-2.0,
CPU) en lugar de ElevenLabs. Clona la voz del clip `assets/voz_referencia/mario.wav` (`tts.voicestudio` en `config.yaml`),
así se mantiene la voz «Mario» de los vídeos anteriores. No gasta créditos ni necesita red (salvo la primera descarga).
1. Una sola vez por contenedor: `python3 scripts/voz_voicestudio.py setup` (instala el motor en `~/.voicestudio-canal`;
   necesita acceso a github.com, huggingface.co y download.pytorch.org; los pesos pesan ~0,4 GB).
2. `python3 scripts/story_<tema>.py` y `python3 scripts/voz_voicestudio.py list <slug>`: texto exacto de cada escena.
3. `python3 scripts/voz_voicestudio.py apply <slug>`: genera un `.wav` por escena (≈ 5 s por escena en CPU) en
   `assets/voice_local/<slug>/` y rellena `voice_clip`. Re-exportar el guion borra `voice_clip`: relanza `apply` (reutiliza
   las tomas hechas; borra el `.wav` de una escena —o usa `--force`— para rehacerla).
4. Si el WER marca una escena como dudosa, reescribe la frase o añade el término a `tts.lexicon`.
Para cambiar de voz basta otro clip de 5-10 s en `tts.voicestudio.reference`. ElevenLabs (`scripts/voz_elevenlabs.py`,
conector de Claude) sigue disponible como alternativa de pago; los vídeos ya entregados conservan sus tomas.

## 3 · Previsualizar y producir
```bash
python3 scripts/story_<tema>.py                       # exporta el JSON y valida índices de palabra
python -m fabrica still stories/<slug>.json all       # fotogramas de cada escena → output/<slug>/qa/
python -m fabrica make stories/<slug>.json            # música, escenas, subtítulos, render, QA (la voz ya está aplicada)
python -m fabrica regen <slug> s07                    # rehace solo una escena
python -m fabrica deliver <slug>                     # PARA_SUBIR/<NN>_<slug>/ (vídeo, miniatura, textos)
```
Revisa las imágenes (hoja de contactos `output/<slug>/qa/contact_sheet.jpg`) y corrige solapes,
textos cortados, elementos fuera de cuadro y personajes tapados antes de dar el vídeo por bueno.

## 4 · Control de calidad (debe pasar todo)
`output/<slug>/qa/report.md`: formato 1080×1920 H.264/AAC 30 fps, duración, WER de la voz,
silencios < 0,9 s, subtítulos sincronizados, música ≥ 10 dB bajo la voz, −14 LUFS, sin negros ni
congelados, escenas ≤ 5,5 s, gancho ≤ 4 s. Si una escena sale «dudosa» en el WER, reescribe la frase
o añade el término a `tts.lexicon`.

## 5 · Entrega
Entrega con `python -m fabrica deliver <slug>` (queda en `PARA_SUBIR/<NN>_<slug>/`; al publicarse, `python -m fabrica published <slug>` lo archiva en `samples/`), haz commit y push en la rama de trabajo, y envía al usuario el MP4, la
miniatura y `PUBLICAR.md`. Nada se publica sin `python -m fabrica approve <slug>`.
Indica qué datos conviene verificar si no se pudieron contrastar con fuentes en línea.
