"""Narration (Kokoro bm_george) + word timing (Whisper). Usage: python3 voice.py WORK name [name ...]"""
import json, os, sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from spec import SHORTS
WORK = sys.argv[1]; NAMES = sys.argv[2:] or list(SHORTS)
from kokoro_onnx import Kokoro
k = Kokoro(f"{WORK}/voices/kokoro-v1.0.onnx", f"{WORK}/voices/voices-v1.0.bin")
from faster_whisper import WhisperModel
wm = WhisperModel("base.en", device="cpu", compute_type="int8")
SPEED = float(os.environ.get("SPEED", "1.15"))
for n in NAMES:
    d = f"{WORK}/{n}"; os.makedirs(d, exist_ok=True); durs, wt = [], []
    for i, line in enumerate(SHORTS[n]["lines"]):
        a, sr = k.create(line[1], voice="bm_george", speed=SPEED, lang="en-gb"); a = np.asarray(a, np.float32)
        e = np.where(np.abs(a) > .01)[0]; a = a[max(0, e[0] - int(.02 * sr)) if i == 0 else 0: e[-1] + int(.08 * sr)]   # no silence before the first word
        a = a / np.abs(a).max() * .9; sf.write(f"{d}/v{i}.wav", (a * 32767).astype(np.int16), sr, subtype="PCM_16"); durs.append(len(a) / sr)
        ws = [w for seg in wm.transcribe(resample_poly(a, 16000, sr).astype(np.float32), language="en", word_timestamps=True)[0] for w in seg.words]
        cw = line[0].split(); M = len(ws)
        wt.append([(ws[min(M - 1, int(j * M / len(cw)))].start, ws[min(M - 1, max(int(j * M / len(cw)), int((j + 1) * M / len(cw)) - 1))].end) for j in range(len(cw))])
    json.dump({"durs": durs, "wt": wt}, open(f"{d}/timing.json", "w"))
    print(n, round(sum(durs) + .15 * len(durs) + .3, 1), "s", flush=True)
