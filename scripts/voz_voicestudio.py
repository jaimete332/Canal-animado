"""Voz LOCAL y gratuita (motor MOSS-TTS-Nano de VoiceStudio) para los vídeos nuevos del canal.

Sustituye a ElevenLabs: sin créditos, sin red, una toma por escena. La voz es la de la referencia
`assets/voz_referencia/mario.wav` (clonación; cámbiala por otro clip de 5-10 s para cambiar de voz).

  python3 scripts/voz_voicestudio.py setup               # instala MOSS-TTS-Nano en un entorno aparte (una vez)
  python3 scripts/voz_voicestudio.py list  <slug>        # texto exacto de cada escena
  python3 scripts/voz_voicestudio.py apply <slug> [--force]
        # genera <id>.wav por escena -> assets/voice_local/<slug>/ y rellena `voice_clip` en la historia

Tras `apply`, `python -m fabrica make stories/<slug>.json` alinea las palabras con las pausas reales.
Si re-exportas el guion (python3 scripts/story_<tema>.py) se borra `voice_clip`: vuelve a lanzar `apply` (los
clips ya generados se reutilizan; `--force` los rehace, y borra el .wav de una escena para rehacer solo esa).
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from fabrica.core.config import load_config  # noqa: E402
from fabrica.tts.narrator import normalize_numbers  # noqa: E402


def _cfg() -> dict:
    return load_config()["tts"]["voicestudio"]


def _spoken(text: str, lexicon: dict) -> str:
    t = normalize_numbers(text)
    for k, v in lexicon.items():
        t = re.sub(rf"\b{re.escape(k)}\b", v, t)
    return t


def _story(slug: str) -> tuple[Path, dict]:
    f = ROOT / "stories" / f"{slug}.json"
    return f, json.loads(f.read_text(encoding="utf-8"))


def cmd_setup() -> None:
    c = _cfg()
    home = Path(c["home"]).expanduser()
    repo, venv = home / "moss-tts-nano", home / "venv"
    home.mkdir(parents=True, exist_ok=True)
    if not repo.exists():
        subprocess.run(["git", "clone", "--depth", "1", "https://github.com/OpenMOSS/MOSS-TTS-Nano", str(repo)], check=True)
    if not venv.exists():
        subprocess.run(["uv", "venv", "--python", "3.11", str(venv)], check=True)
    env = {"VIRTUAL_ENV": str(venv), "PATH": "/usr/local/bin:/usr/bin:/bin:/root/.local/bin"}
    subprocess.run(["uv", "pip", "install", "--extra-index-url", "https://download.pytorch.org/whl/cpu",
                    "--index-strategy", "unsafe-best-match", "-e", str(repo), "WeTextProcessing>=1.0.4.1", "soundfile"],
                   check=True, env=env)
    print(f"MOSS-TTS-Nano listo en {home} (los pesos, ~0,4 GB, se descargan de Hugging Face en el primer uso).")


def cmd_list(slug: str) -> None:
    lex = load_config()["tts"].get("lexicon", {}) or {}
    _, d = _story(slug)
    total = 0
    for s in d["scenes"]:
        t = _spoken(s["narration"], lex)
        total += len(t)
        print(f"{s['id']}\t{len(t)}\t{t}")
    print(f"\nTOTAL {total} caracteres en {len(d['scenes'])} escenas · coste 0 (local)")


def cmd_apply(slug: str, force: bool) -> None:
    c = _cfg()
    home = Path(c["home"]).expanduser()
    py, repo = home / "venv" / "bin" / "python", home / "moss-tts-nano"
    if not py.exists():
        sys.exit("Falta el motor: ejecuta primero  python3 scripts/voz_voicestudio.py setup")
    lex = load_config()["tts"].get("lexicon", {}) or {}
    f, d = _story(slug)
    raw = ROOT / "assets" / "voice_local" / slug / "raw"
    out = ROOT / "assets" / "voice_local" / slug
    job = {"repo": str(repo), "reference": str(ROOT / c["reference"]), "out_dir": str(raw), "force": force,
           "scenes": [{"id": s["id"], "text": _spoken(s["narration"], lex)} for s in d["scenes"]]}
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
        json.dump(job, tf, ensure_ascii=False)
    subprocess.run([str(py), str(ROOT / "scripts" / "_moss_worker.py"), tf.name], check=True)
    for s in d["scenes"]:
        wav = out / f"{s['id']}.wav"
        filt = f"atempo={c['speed']}" if abs(float(c["speed"]) - 1.0) > 1e-3 else "anull"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw / f"{s['id']}.wav"), "-filter:a", filt,
                        "-ar", "24000", "-ac", "1", str(wav)], check=True)
        s["voice_clip"] = str(wav.relative_to(ROOT))
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(d['scenes'])} escenas con voice_clip → {out.relative_to(ROOT)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["setup"]:
        cmd_setup()
    elif a[:1] == ["list"] and len(a) == 2:
        cmd_list(a[1])
    elif a[:1] == ["apply"] and len(a) >= 2:
        cmd_apply(a[1], "--force" in a)
    else:
        sys.exit(__doc__)
