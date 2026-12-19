"""Synthesize one wav per script line with edge-tts (cached by text).
usage: tts.py <project_dir>      reads script.json + config.json (voice, rate)"""
import json, asyncio, subprocess, sys, os, edge_tts, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
P = os.path.abspath(sys.argv[1]); os.chdir(P)
C = json.load(open("config.json")); S = json.load(open("script.json"))
VOICE, RATE = C.get("voice", "zh-CN-YunxiNeural"), C.get("rate", "+8%")
os.makedirs("audio", exist_ok=True)
async def one(i, text):
    key = f"{VOICE}|{RATE}|{text}"; kf = f"audio/l{i:02d}.key"
    if os.path.exists(f"audio/l{i:02d}.wav") and os.path.exists(kf) and open(kf).read() == key: return
    mp3 = f"audio/l{i:02d}.mp3"
    await edge_tts.Communicate(text, VOICE, rate=RATE).save(mp3)
    subprocess.run([FF, "-v", "error", "-y", "-i", mp3, "-ar", "48000", "-ac", "1", f"audio/l{i:02d}.wav"], check=True)
    open(kf, "w").write(key)
async def main():
    items = [l for s in S for l in s["lines"]]; sem = asyncio.Semaphore(6)
    async def g(i, t):
        async with sem:
            for _ in range(4):
                try: return await one(i, t)
                except Exception as e: print("retry", i, e); await asyncio.sleep(2)
            raise SystemExit(f"failed line {i}")
    await asyncio.gather(*[g(i, t) for i, t in enumerate(items)])
    print(len(items), "lines ok")
asyncio.run(main())
