"""Trabajador de MOSS-TTS-Nano (se ejecuta con el Python del entorno de MOSS, no con el del proyecto).

Lee un JSON {"repo","reference","out_dir","scenes":[{"id","text"}]} y genera <out_dir>/<id>.wav (mono, 48 kHz)
clonando la voz de la referencia. Carga el modelo una sola vez. Lo lanza scripts/voz_voicestudio.py.
"""
import json
import sys
from pathlib import Path

job = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
repo = Path(job["repo"])
sys.path.insert(0, str(repo))
import infer  # noqa: E402  (del repositorio de MOSS-TTS-Nano)
from text_normalization_pipeline import WeTextProcessingManager, prepare_tts_request_texts  # noqa: E402

infer.set_logging()
args = infer.parse_args(["--text", "x"])
device = infer.resolve_device("cpu")
model = infer.load_model(args.checkpoint, device=device, dtype=infer.resolve_dtype("auto", device))
samp = infer.resolve_sampling_kwargs(args)
mgr = WeTextProcessingManager()
snap = mgr.ensure_ready()
if not snap.ready:
    raise SystemExit(snap.error or snap.message)

out = Path(job["out_dir"])
out.mkdir(parents=True, exist_ok=True)
for s in job["scenes"]:
    dst = out / f"{s['id']}.wav"
    if dst.exists() and not job.get("force"):
        continue
    prep = prepare_tts_request_texts(text=s["text"], prompt_text="", voice="", enable_wetext=True,
                                     enable_normalize_tts_text=True, text_normalizer_manager=mgr)
    model.inference(text=str(prep["text"]), output_audio_path=str(dst), mode="voice_clone",
                    prompt_text=None, prompt_audio_path=job["reference"], reference_audio_path=None,
                    text_tokenizer_path=None, audio_tokenizer_type=infer.MOSS_AUDIO_TOKENIZER_TYPE,
                    audio_tokenizer_pretrained_name_or_path=args.audio_tokenizer_pretrained_name_or_path,
                    device=device, nq=None, max_new_frames=args.max_new_frames,
                    voice_clone_max_text_tokens=args.voice_clone_max_text_tokens,
                    voice_clone_max_memory_per_sample_gb=args.voice_clone_max_memory_per_sample_gb,
                    do_sample=True, use_kv_cache=True, **samp)
    print("OK", s["id"], flush=True)
