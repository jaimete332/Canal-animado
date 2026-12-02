# El canal como empresa de agentes (Paperclip)

`paperclip/hipoteticos/` es un paquete de empresa para [Paperclip](https://github.com/paperclipai/paperclip):
7 agentes de IA que organizan el canal y trabajan con la fábrica de este repositorio. **Tú eres el consejo:**
apruebas cada publicación y cada gasto. Los agentes no publican nada solos.

| Agente | Qué hace | Skills |
|---|---|---|
| Director (CEO) | Plan semanal, prioridades, objetivo de monetización | monetizacion-youtube, calendario-publicacion, investigar-nicho |
| Investigador del nicho | Qué funciona en el nicho, ideas, guía de estilo (lunes) | investigar-nicho |
| Guionista | Guiones con datos y fuentes | crear-short, investigar-nicho |
| Verificador | Comprueba datos, políticas y originalidad | monetizacion-youtube |
| Productor | Render con la fábrica y control de calidad | crear-short |
| Publicación y comunidad | Calendario, fichas, pide tu aprobación, borradores de respuestas | calendario-publicacion, monetizacion-youtube |
| Analista de crecimiento | Métricas y progreso hacia la monetización (domingos) | monetizacion-youtube, investigar-nicho |

Rutinas: investigación (lunes 8:13), producción semanal (lunes 9:37) e informe (domingos 19:47), hora de Madrid.

## Instalación en tu ordenador (una vez, ~30 min)

1. **Requisitos:** [Node.js 24.11+](https://nodejs.org), Git, Python 3.11+, ffmpeg y
   **Claude Code** con tu cuenta iniciada (`npm install -g @anthropic-ai/claude-code` y luego `claude`).
2. **El repositorio y la fábrica:**
   ```bash
   git clone -b claude/youtube-shorts-automation-qkjrhy https://github.com/jaimete332/canal-animado.git
   cd canal-animado
   ./scripts/setup.sh          # dependencias de Python y modelos de voz/QA (~850 MB)
   ```
3. **Paperclip:**
   ```bash
   npx paperclipai@latest onboard --yes      # abre http://localhost:3100
   ```
4. **Importar la empresa** (desde la carpeta del repositorio):
   ```bash
   npx paperclipai company import ./paperclip/hipoteticos --target new --dry-run   # vista previa
   npx paperclipai company import ./paperclip/hipoteticos --target new
   ```
5. **En la web de Paperclip** (`http://localhost:3100`):
   - En cada agente, pon como **directorio de trabajo** la ruta de tu carpeta `canal-animado`.
   - Elige modelo: Opus para Director y Guionista; Sonnet para el resto abarata mucho.
   - Fija un **presupuesto mensual** (empresa y agentes). Por defecto es ilimitado.
   - Las rutinas y los latidos llegan **pausados**: actívalos cuando quieras que empiecen.
   - Si quieres, añade `YOUTUBE_API_KEY` como secreto de la empresa.
6. **Usar también tu plan de Gemini (opcional, ahorra uso de Claude):**
   - Instala Gemini CLI (`npm install -g @google/gemini-cli`), ejecuta `gemini` una vez y elige
     «Iniciar sesión con Google» con la cuenta que tiene el plan de pago.
   - En Paperclip, abre **Investigador del nicho**, **Publicación y comunidad** y **Analista de crecimiento** →
     configuración del agente → *Harness/Adapter*: **Gemini CLI**, modelo `auto`, mismo directorio de trabajo.
     Pulsa «Test Environment» para comprobarlo.
   - Deja en Claude a Director, Guionista, Verificador y Productor (programan y renderizan con la fábrica).
   - Decide tú si permites que actúen sin pedir confirmación (opción «yolo» de Gemini): es más cómodo pero
     menos controlado; los agentes, en cualquier caso, no publican sin tu aprobación.
7. **Arrancar:** completa la tarea «Configurar el canal y las credenciales» y escribe al Director en el chat:
   «Arranca el plan de la semana».

Para volver a arrancar Paperclip otro día: `npx paperclipai run`.

## Expectativas honestas
- La monetización (1.000 suscriptores y 10 M de visualizaciones de Shorts en 90 días) **no está garantizada**:
  depende de que la audiencia responda. Los agentes optimizan la constancia, la calidad y los experimentos.
- YouTube no monetiza contenido «no auténtico» producido en masa. Por eso hay verificador, variedad de temas y tu
  revisión de cada vídeo.
- Coste: los agentes consumen tu plan de Claude o tu API. Empieza con presupuestos bajos y amplía si compensa.
