"""Native caption composite, MP4 mux and integrity checks for export_final.py."""
import csv
from fractions import Fraction
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

FF = [os.environ.get("FFMPEG", "C:/Program Files/Krita (x64)/bin/ffmpeg.exe"),
      "-hide_banner", "-loglevel", "error", "-xerror"]
SIZE = (1080, 1920)
FPS = 24
COUNT = 629
IMPACTS = [80, 85, 90, 251, 256, 261, 344, 349, 354, 419, 424, 429]


def captions(root):
    with (root / "planning/pass6/caption-cues.csv").open(encoding="utf-8-sig") as f:
        cues = list(csv.DictReader(f))
    if [int(c["first_frame"]) for c in cues if c["caption"] == "HUSS!"] != IMPACTS:
        raise ValueError("Huss timing differs from the approved edit")
    return {i: c["caption"] for c in cues
            for i in range(int(c["first_frame"]), int(c["last_frame"]) + 1)}


def composite(image, frame, word, font):
    # Same three caption bands as Pass 6.2, typeset at native resolution.
    height = .72 if 182 <= frame <= 412 else .58
    if 203 <= frame <= 235 or 249 <= frame <= 258 or 301 <= frame <= 326:
        height = .82
    draw = ImageDraw.Draw(image)
    x0, y0, x1, y1 = draw.textbbox((0, 0), word, font=font, stroke_width=6)
    pos = ((image.width - x0 - x1) / 2, image.height * height - (y0 + y1) / 2)
    if pos[0] + x0 < 0 or pos[0] + x1 > image.width:
        raise ValueError(f"Caption exceeds frame at F{frame}")
    draw.text(pos, word, font=font, fill="white", stroke_width=6, stroke_fill="#19151a")


def packets(path, track):
    return subprocess.check_output([*FF, "-i", path, "-map", track, "-c", "copy",
                                    "-f", "framehash", "-"], text=True)


def verify(path, approved):
    # Framehash includes compressed packet hashes, PTS, durations and codec data.
    audio = packets(path, "0:a:0")
    if "#codec_id 0: aac" not in audio or audio != packets(approved, "0:a:0"):
        raise ValueError("Audio packets or timestamps differ from the approved export")
    video = packets(path, "0:v:0")
    if "#codec_id 0: h264" not in video or "#dimensions 0: 1080x1920" not in video:
        raise ValueError("Unexpected video format")
    scale = Fraction(video.split("#tb 0: ")[1].splitlines()[0])
    timing = [tuple(int(v) * scale for v in row.split(",")[2:4])
              for row in video.splitlines() if not row.startswith("#")]
    if sorted(timing) != [(Fraction(i, FPS), Fraction(1, FPS)) for i in range(COUNT)]:
        raise ValueError("Unexpected frame count, timestamp or duration")
    subprocess.run([*FF, "-i", path, "-map", "0:v:0", "-map", "0:a:0",
                    "-f", "null", "-"], check=True)
    print("Verified H.264 1080x1920, 629 frames at 24 fps, matching AAC and full decode.")


def assemble(root, picture):
    approved = root / "previews/pass62/BYES-Reel-pass6.2.mp4"
    target = root / "exports/BYES-Reel-Final.mp4"
    temp = target.with_suffix(".partial.mp4")
    words = captions(root)
    font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 72)
    # The preview contributes only the approved AAC. Every pixel comes from
    # a full-size Eevee render or the native caption layer.
    command = [*FF, "-y", "-f", "rawvideo", "-pixel_format", "rgb24",
               "-video_size", "1080x1920", "-framerate", str(FPS), "-i", "pipe:0",
               "-i", approved, "-map", "0:v:0", "-map", "1:a:0",
               "-vf", "scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p",
               "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               "-c:v", "libopenh264", "-profile:v", "high", "-coder", "cabac",
               "-b:v", "18M", "-g", "48", "-c:a", "copy", "-movflags", "+faststart", temp]
    print("Compositing and encoding", flush=True)
    with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
        with encoder.stdin as stream:
            previous = None
            for i in range(1, COUNT + 1):
                source = picture(i)
                key = (source, words.get(i))
                if key != previous:
                    with Image.open(source) as image:
                        if image.size != SIZE or image.mode != "RGB":
                            raise ValueError(f"Expected a native RGB render at F{i}")
                        if i in words:
                            composite(image, i, words[i], font)
                        data = image.tobytes()
                    previous = key
                stream.write(data)
        if encoder.wait():
            raise RuntimeError("Final encode failed")
    verify(temp, approved)
    temp.replace(target)
    print(target)
