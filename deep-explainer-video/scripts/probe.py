"""Print duration / size / codecs of the final mp4 (no ffprobe needed).
usage: probe.py <file.mp4>"""
import sys, subprocess, re, imageio_ffmpeg
r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-i", sys.argv[1]], capture_output=True, text=True).stderr
for l in r.splitlines():
    if re.search(r"Duration|Stream", l): print(l.strip())
