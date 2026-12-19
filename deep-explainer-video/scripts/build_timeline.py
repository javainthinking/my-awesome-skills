"""Concatenate line wavs with gaps -> audio/narration.wav, film/timeline.js(.json).
usage: build_timeline.py <project_dir>   gaps from config.json (intro, gap, scene_gap, tail)"""
import json, wave, sys, os, numpy as np
P = os.path.abspath(sys.argv[1]); os.chdir(P)
C = json.load(open("config.json")); S = json.load(open("script.json"))
SR = 48000; INTRO = C.get("intro", 1.8); GAP = C.get("gap", 0.30); SCENE_GAP = C.get("scene_gap", 0.75); TAIL = C.get("tail", 3.5)
def silence(sec): return np.zeros(int(round(sec * SR)), dtype=np.int16)
t = INTRO; lines = []; scenes = []; chunks = [silence(INTRO)]; k = 0
for si, s in enumerate(S):
    if si: t += SCENE_GAP; chunks.append(silence(SCENE_GAP))
    s0 = t
    for j, text in enumerate(s["lines"]):
        if j: t += GAP; chunks.append(silence(GAP))
        w = wave.open(f"audio/l{k:02d}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
        d = len(a) / SR
        lines.append({"i": k, "scene": s["scene"], "k": j, "text": text, "start": round(t, 3), "end": round(t + d, 3)})
        chunks.append(a); t += d; k += 1
    scenes.append({"id": s["scene"], "start": round(s0 - (0 if si else INTRO), 3), "end": round(t + SCENE_GAP / 2, 3)})
chunks.append(silence(TAIL)); t += TAIL; scenes[-1]["end"] = round(t, 3)
for a, b in zip(scenes, scenes[1:]):
    a["end"] = b["start"] = round((a["end"] + b["start"]) / 2 if b["start"] > a["end"] else a["end"], 3)
w = wave.open("audio/narration.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate(chunks).tobytes()); w.close()
TL = {"DUR": round(t, 3), "lines": lines, "scenes": scenes}
json.dump(TL, open("film/timeline.json", "w"), ensure_ascii=False, indent=1)
open("film/timeline.js", "w").write("window.TL=" + json.dumps(TL, ensure_ascii=False) + ";")
print(f"DUR {t:.2f}s  lines {k}")
for s in scenes: print(f"  {s['id']:<10} {s['start']:7.2f} – {s['end']:7.2f}")
