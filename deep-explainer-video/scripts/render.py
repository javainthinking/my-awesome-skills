"""Render film/film.html frame by frame and mux with narration.
usage: render.py <project_dir> [--shots t1,t2,...] [--cover] [--fps 30] [--workers 6]
  --shots  stills to shots/tNNNN.NN.jpg for review (no video)
  --cover  export out/cover.png (frame at t=0)
  (none)   full render to config.json "output" (default out/video.mp4)"""
import sys, os, json, subprocess, asyncio, shutil, time
from playwright.async_api import async_playwright
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.abspath(sys.argv[1]); FILM = os.path.join(ROOT, "film", "film.html")
C = json.load(open(os.path.join(ROOT, "config.json")))
args = sys.argv[2:]; opt = lambda k, d: args[args.index(k) + 1] if k in args else d
FPS = int(opt("--fps", C.get("fps", 30))); WORKERS = int(opt("--workers", 6)); SHOTS = opt("--shots", None)
async def open_page(br):
    p = await br.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    errs = []; p.on("pageerror", lambda e: errs.append(str(e)))
    await p.goto("file://" + FILM)
    try: await p.wait_for_function("window.__ready===true", timeout=20000)
    except Exception: raise SystemExit("page never set __ready: " + "\n".join(errs))
    await p.evaluate("document.fonts.ready"); await p.wait_for_timeout(300)
    if errs: raise SystemExit("page errors: " + "\n".join(errs))
    return p
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(args=["--allow-file-access-from-files"])
        if SHOTS or "--cover" in args:
            p = await open_page(br)
            if "--cover" in args:
                os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
                await p.evaluate("window.seek(0)"); await p.screenshot(path=os.path.join(ROOT, "out", "cover.png")); print("out/cover.png")
            if SHOTS:
                os.makedirs(os.path.join(ROOT, "shots"), exist_ok=True)
                for t in SHOTS.split(","):
                    await p.evaluate(f"window.seek({float(t)})")
                    await p.screenshot(path=os.path.join(ROOT, "shots", f"t{float(t):07.2f}.jpg"), type="jpeg", quality=85)
                print(len(SHOTS.split(",")), "shots")
            await br.close(); return
        dur = await (await open_page(br)).evaluate("window.DUR")
        N = int(round(dur * FPS)); fr = os.path.join(ROOT, ".frames"); shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
        pages = [await open_page(br) for _ in range(WORKERS)]; done = [0]; t0 = time.time()
        async def work(w, p):
            for i in range(w, N, WORKERS):
                await p.evaluate(f"window.seek({i / FPS})")
                await p.screenshot(path=os.path.join(fr, f"{i:06d}.jpg"), type="jpeg", quality=93)
                done[0] += 1
                if done[0] % 300 == 0: print(f"{done[0]}/{N} {time.time()-t0:.0f}s", flush=True)
        await asyncio.gather(*[work(w, p) for w, p in enumerate(pages)])
        await br.close()
    out = os.path.join(ROOT, C.get("output", "out/video.mp4")); os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run([FF, "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(fr, "%06d.jpg"), "-i", os.path.join(ROOT, "audio", "narration.wav"),
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-vf", "scale=in_range=pc:out_range=tv,format=yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], check=True)
    shutil.rmtree(fr, ignore_errors=True)
    print("done", out, f"{time.time() - t0:.0f}s")
asyncio.run(main())
