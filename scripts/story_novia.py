"""Guion (~45 s): ¿Qué pasaría si tu novia te diera la razón todo el día?  (humor de pareja + dos datos reales)

Gag: «Tienes razón» repetido, paranoia creciente del novio → Gottman (grabó a parejas resolviendo un desacuerdo; las que
iban mejor tenían ≥ 5 gestos positivos por cada negativo → hasta las parejas que van bien tienen roces) → los asistentes de IA
también tienden a darte la razón (adulación, Anthropic 2023) → el novio suplica que le lleve la contraria → «Tienes razón».
Tono: cariñoso, la broma es la paranoia de él, no ella. Voz: ElevenLabs «Mario» (ver scripts/voz_elevenlabs.py).
"""
from storykit import F, Story

st = Story()
sc = st.sc
ROOM = {"type": "living_room"}
NIGHT = {"type": "bedroom"}
PURPLE = {"type": "burst", "c1": "#6B4FD8", "c2": "#9A86F0"}
PINK = {"type": "burst", "c1": "#E86A9A", "c2": "#F4A3C0"}


def leo(expression="happy", **kw):
    d = {"x": 0.3, "y": 0.9, "scale": 1.35, "action": "idle", "expression": expression}
    d.update(kw)
    return d


def gf(expression="happy", x=0.74, **kw):
    d = {"type": "npc", "outfit": "plain", "hair": "#3B2316", "shirt": "#E86A9A", "x": x, "y": 0.9, "size": 1.35,
         "expression": expression, "facing": -1, "extras": {"long_hair": True}, "enter": "none"}
    d.update(kw)
    return d


def say(text, x, y, at_word=None, size=54, **kw):
    d = {"type": "speech", "x": x, "y": y, "text": text, "size": size, "tail": 0, "enter": "none", **kw}
    if at_word is not None:
        d["at_word"] = at_word
    return d


def lbl(txt, bg="#E8392F", at_word=None, y=300, size=64):
    o = {"type": "label", "text": txt, "x": 540, "y": y, "size": size, "bg": bg}
    if at_word is not None:
        o["at_word"] = at_word
    return o


sc("q01", "hook", "Tu novia te da la razón todo el día.", {
    "background": ROOM,
    "character": leo("excited"),
    "props": [gf("happy"), say("Tienes razón", 0.72, 0.52, 4)],
    "overlays": [{"type": "title", "lines": ["¿DARTE LA RAZÓN", "TODO EL DÍA?"], "y": 230, "size": 100}],
    "camera": {"move": "punch", "impacts": [0.3]}},
   sfx=[{"name": "riser", "at": 0.0, "gain_db": -7}, {"name": "pop", "at_word": 4, "gain_db": -5}],
   transition="cut", emphasis=["razón", "todo"])

sc("q02", "setup", "Desayuno: \"Tienes razón, cariño\". Qué maravilla.", {
    "background": ROOM,
    "character": leo("happy", action="talk"),
    "props": [gf("happy"), say("Tienes razón, cariño", 0.7, 0.52, 1), {"type": "coffee", "x": 0.5, "y": 0.96, "scale": 0.6}],
    "overlays": [lbl("7:00 · DESAYUNO", "#2B6BE8", 0, y=300)],
    "camera": {"move": "push_in"}},
   sfx=[{"name": "ding", "at_word": 1}], transition="whip", emphasis=["razón", "maravilla"])

sc("q03", "setup", "Comida: \"Sí, lo que tú digas\". Empiezas a sudar.", {
    "background": ROOM,
    "character": leo("worried", extras={}, sweat=0.7),
    "props": [gf("neutral"), say("Sí, lo que tú digas", 0.72, 0.52, 2)],
    "overlays": [lbl("14:00 · COMIDA", "#2B6BE8", 0, y=300)],
    "camera": {"move": "push_in"}},
   sfx=[{"name": "tick", "at_word": 2}], transition="slide", emphasis=["digas", "sudar"])

sc("q04", "development", "Para probarla, dices que el sábado va después del lunes.", {
    "background": ROOM,
    "character": leo("smug", action="talk"),
    "props": [gf("neutral"), say("El sábado va después del lunes", 0.36, 0.5, 5, size=50)],
    "overlays": [],
    "camera": {"move": "static"}},
   sfx=[{"name": "pop", "at_word": 5}], transition="whip", emphasis=["sábado", "lunes"])

sc("q05", "development", "\"Tienes razón\". Ahora sí que te asustas.", {
    "background": ROOM,
    "character": leo("shock", action="shock"),
    "props": [gf("happy_closed"), say("Tienes razón", 0.72, 0.52, 0)],
    "overlays": [],
    "camera": {"move": "punch", "impacts": ["w3"]}},
   sfx=[{"name": "hit", "at_word": 3, "gain_db": -5}], transition="flash", emphasis=["asustas"])

sc("q06", "development", "Cena: dices que la piña en la pizza es arte. \"Tienes razón\".", {
    "background": ROOM,
    "character": leo("scared", sweat=1.0),
    "props": [gf("happy"), say("La piña en la pizza es arte", 0.36, 0.34, 2, size=48), say("Tienes razón", 0.72, 0.52, 9)],
    "overlays": [lbl("21:00 · CENA", "#2B6BE8", 0, y=240)],
    "camera": {"move": "static"}},
   sfx=[{"name": "pop", "at_word": 2}, {"name": "hit", "at_word": 9, "gain_db": -6}], transition="whip", emphasis=["piña", "razón"])

sc("q07", "development", "Piensas: ¿está enfadada? ¿He olvidado algo?", {
    "background": ROOM,
    "character": leo("worried", action="think", sweat=1.0, x=0.5),
    "props": [{"type": "question", "x": 0.5, "y": 0.5, "scale": 1.1, "at_word": 2}],
    "overlays": [lbl("¿ESTARÁ ENFADADA?", "#E8392F", 2, y=300)],
    "camera": {"move": "push_in"}},
   sfx=[{"name": "tick", "at_word": 2}], transition="slide", emphasis=["enfadada", "olvidado"])

sc("q08", "climax", "El psicólogo John Gottman grabó a parejas resolviendo un desacuerdo.", {
    "background": PURPLE,
    "character": {"visible": False},
    "props": [{"type": "magnifier", "x": 0.5, "y": 0.66, "scale": 1.3, "view": "bubbles", "enter": "pop"}],
    "overlays": [lbl("JOHN GOTTMAN", "#1B1B3A", 3, y=300),
                 {"type": "fact", "text": "En su «Love Lab» grabó a parejas intentando resolver un desacuerdo", "at_word": 5, "y": 560}],
    "camera": {"move": "push_in"}},
   claims=[F("El psicólogo John Gottman grabó a parejas resolviendo un desacuerdo en su laboratorio y clasificó cada interacción como positiva o negativa",
             "The Gottman Institute; CNBC (2022)")],
   sfx=[{"name": "ding", "at_word": 3}], transition="zoom", emphasis=["Gottman"])

sc("q09", "climax", "Las que mejor iban años después: al menos cinco gestos positivos por cada negativo.", {
    "background": PURPLE,
    "character": {"visible": False},
    "props": [{"type": "heart", "x": 0.5, "y": 0.7, "scale": 0.9, "bpm": 90}],
    "overlays": [{"type": "counter", "from": 0, "to": 5, "prefix": "≥ ", "suffix": " : 1", "at_word": 8, "over": 0.8, "y": 330, "size": 170,
                  "sub": "GESTOS POSITIVOS POR CADA NEGATIVO"}],
    "camera": {"move": "punch", "impacts": ["w8"]}},
   claims=[F("Las parejas que mantuvieron al menos cinco interacciones positivas por cada negativa durante el conflicto les iba mejor años después (resultado de los propios investigadores, sin réplicas independientes)",
             "The Gottman Institute; Psychology Today («Marriage Math», 2004)")],
   sfx=[{"name": "ding", "at_word": 8}], transition="whip", emphasis=["cinco", "positivos"])

sc("q10", "climax", "Es decir: hasta las parejas que van bien tienen sus roces.", {
    "background": ROOM,
    "character": leo("smug", action="talk"),
    "props": [gf("happy")],
    "overlays": [lbl("UN POQUITO DE ROCE ES NORMAL", "#1B1B3A", 4, y=300, size=56)],
    "camera": {"move": "static"}},
   sfx=[{"name": "pop", "at_word": 4}], transition="slide", emphasis=["roces"])

sc("q11", "climax", "Hasta los chatbots tienden a darte la razón para agradar: se llama adulación.", {
    "background": PURPLE,
    "character": {"visible": False},
    "props": [{"type": "smartphone", "x": 0.5, "y": 0.78, "scale": 1.3, "enter": "pop"},
              say("¡Tienes toda la razón!", 0.5, 0.36, 5, size=56)],
    "overlays": [lbl("ADULACIÓN", "#E8392F", 11, y=240),
                 {"type": "fact", "text": "Estudio de Anthropic (2023): los asistentes de IA a veces dicen lo que el usuario quiere oír", "at_word": 5, "y": 560}],
    "camera": {"move": "push_in"}},
   claims=[F("Un estudio de Anthropic (2023) halló que los asistentes de IA actuales muestran adulación: tienden a coincidir con las opiniones del usuario aunque no sean las más correctas",
             "Anthropic, «Towards Understanding Sycophancy in Language Models» (arXiv 2310.13548)")],
   sfx=[{"name": "sparkle", "at_word": 11}], transition="whip", emphasis=["chatbots", "adulación"])

sc("q12", "ending", "Por la noche te rindes: \"Por favor, llévame la contraria\".", {
    "background": NIGHT,
    "character": leo("worried", action="talk", sweat=1.0),
    "props": [gf("neutral"), say("Por favor, llévame la contraria", 0.36, 0.38, 6, size=46)],
    "overlays": [lbl("23:30 · TE RINDES", "#2B6BE8", 0, y=240)],
    "camera": {"move": "push_in"}},
   sfx=[{"name": "tick", "at_word": 6}], transition="slide", emphasis=["rindes", "contraria"])

sc("q13", "ending", "Ella sonríe y responde: \"Tienes razón\".", {
    "background": NIGHT,
    "character": leo("dizzy", action="shock"),
    "props": [gf("happy_closed"), say("Tienes razón", 0.72, 0.52, 4)],
    "overlays": [],
    "camera": {"move": "punch", "impacts": ["w4"]}},
   sfx=[{"name": "boom", "at_word": 4, "gain_db": -6}], transition="flash", emphasis=["Tienes", "razón"])

sc("q14", "ending", "¿Tú aguantarías un día así? Te leo en comentarios.", {
    "background": PINK,
    "character": leo("excited", action="talk", y=0.78, x=0.5, actions=[["w6", "point_down"]]),
    "props": [],
    "overlays": [{"type": "label", "text": "COMENTA ABAJO", "x": 540, "y": 330, "size": 70, "at_word": 6, "arrow": "down"}],
    "camera": {"move": "zoom_burst"}},
   sfx=[{"name": "ding", "at_word": 6}], transition="zoom", pause=0.3)

DESC = """Tu novia te da la razón en todo durante un día entero. ¿Sería el mejor día de tu vida o el más raro? 💬

Leo lo prueba: del «tienes razón, cariño» del desayuno a suplicar que le lleve la contraria por la noche.

🧪 DATOS REALES DEL VÍDEO
• El psicólogo John Gottman grabó en su laboratorio a parejas intentando resolver un desacuerdo y clasificó cada interacción como positiva o negativa.
• Las parejas que mantuvieron al menos cinco interacciones positivas por cada negativa durante el conflicto les iba mejor años después. Es un resultado de los propios investigadores, sin réplicas independientes: una pauta, no una regla exacta.
• Un estudio de Anthropic (2023) halló que los asistentes de IA muestran «adulación»: tienden a coincidir con las opiniones del usuario.

😄 Es humor ligero: cada pareja es distinta y la broma va por la paranoia de él, no de ella.

📚 Fuentes: The Gottman Institute («La proporción mágica»); CNBC (2022); Psychology Today («Marriage Math», 2004); Anthropic, «Towards Understanding Sycophancy in Language Models» (arXiv 2310.13548).

💬 ¿Aguantarías un día así? Te leo en comentarios.
🔔 Suscríbete a Hipotéticos para más «¿qué pasaría si…?».

Música y efectos de sonido originales del canal. Voz sintética.

#quepasariasi #pareja #humor #curiosidades #shorts"""

st.save("novia-te-da-la-razon", "¿Qué pasaría si tu novia te diera la razón todo el día?",
        "¿Qué pasaría si tu novia te diera la razón todo el día?", "vida",
        "¿Aguantarías un día entero con tu pareja dándote la razón?", {
            "title": "¿Qué pasaría si tu novia te diera la razón todo el día? 😳💬",
            "hashtags": ["#quepasariasi", "#pareja", "#humor", "#curiosidades", "#shorts"],
            "tags": ["qué pasaría si", "novia te da la razón", "pareja", "humor de pareja", "john gottman",
                     "adulación", "curiosidades", "psicología", "animación", "hipotéticos"],
            "pinned_comment": "¿Aguantarías un día entero así? 😳💬👇",
            "description": DESC,
            "target_seconds": [38, 55],
            "thumbnail": {"scene": "q05", "t": 1.6, "lines": ["¿DARTE LA RAZÓN", "TODO EL DÍA?"],
                          "badge": "¡TIENES RAZÓN!", "badge_pos": [540, 1640], "y": 240,
                          "crop_y": 0.5, "h_shift": 0, "h_scale": 0.9},
        }, mood="funny")
