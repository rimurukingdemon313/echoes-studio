"""Turn one script into a finished video.

    python studio/make.py <slug> <out_dir>

Needs ffmpeg, a DejaVu Serif font, and the Kokoro model files in $KOKORO_DIR.
"""
import concurrent.futures as cf, hashlib, json, os, pathlib, re, subprocess, sys, time, urllib.request

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from check import check

HERE = pathlib.Path(__file__).parent
W, H, FPS = 1920, 1080, 25
RATE = 24000
VOICE, SPEED = "bm_george", 0.92
UA = "EchoesOfHistory/2.0 (https://github.com/rimurukingdemon313/echoes-studio)"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
GOLD, INK = (205, 170, 105), (244, 239, 228)


def run(*args):
    p = subprocess.run([str(a) for a in args], capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(f"{args[0]} failed: {p.stderr[-1500:]}")
    return p.stdout


def seconds(path):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path))


def fetch(image, cache):
    dest = cache / (hashlib.sha1(image["file"].encode()).hexdigest()[:16] + ".img")
    for attempt in range(6):
        if dest.exists():
            return dest
        try:
            with urllib.request.urlopen(urllib.request.Request(image["url"], headers={"User-Agent": UA}), timeout=90) as r:
                dest.write_bytes(r.read())
        except OSError as exc:
            print("retry", image["file"], exc)
            time.sleep(5 * 2 ** attempt)
    raise RuntimeError("could not download " + image["file"])


def plate(src, dest, credit, whole=False):
    """A 1.5x frame. Tall or odd-shaped pictures sit whole on a blurred copy of themselves."""
    big = (W * 3 // 2, H * 3 // 2)
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        im = Image.alpha_composite(Image.new("RGBA", im.size, (236, 231, 220, 255)), im)
    im = ImageOps.exif_transpose(im).convert("RGB")
    if not whole and 1.3 < im.width / im.height < 2.2:
        out = ImageOps.fit(im, big, Image.LANCZOS)
    else:
        out = ImageOps.fit(im, (960, 540)).filter(ImageFilter.GaussianBlur(38)).resize(big, Image.BICUBIC)
        out = ImageEnhance.Brightness(out).enhance(0.38)
        fg = ImageOps.contain(im, (int(big[0] * .86), int(big[1] * .86)), Image.LANCZOS)
        out.paste(fg, ((big[0] - fg.width) // 2, (big[1] - fg.height) // 2))
    out.save(dest, quality=93)
    tag = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(tag)
    f = ImageFont.truetype(FONT.replace("-Bold", ""), 20)
    w = d.textlength(credit, font=f)
    d.rectangle([W - w - 36, H - 46, W, H], fill=(0, 0, 0, 120))
    d.text((W - w - 18, H - 38), credit, font=f, fill=(255, 255, 255, 185))
    tag.save(dest.with_suffix(".png"))


def title_card(src, dest, small, text):
    im = ImageOps.fit(Image.open(src).convert("RGB"), (W * 3 // 2, H * 3 // 2), Image.LANCZOS)
    ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(10))).enhance(0.3).save(dest, quality=92)
    tag = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(tag)
    size = 92
    while d.textlength(text, font=ImageFont.truetype(FONT, size)) > W - 240:
        size -= 4
    d.text((W / 2, H / 2 - 92), small, font=ImageFont.truetype(FONT, 30), fill=GOLD, anchor="mm")
    d.text((W / 2, H / 2), text, font=ImageFont.truetype(FONT, size), fill=INK, anchor="mm")
    d.rectangle([W / 2 - 70, H / 2 + 80, W / 2 + 70, H / 2 + 83], fill=GOLD)
    tag.save(dest.with_suffix(".png"))


def clip(job):
    """One slow move over one plate. Alternates pushing in, pulling out and drifting."""
    src, dest, frames, n = job
    p = f"on/{max(frames - 1, 1)}"
    z = [f"1+0.09*{p}", f"1.09-0.09*{p}", "1.08", "1.08"][n % 4]
    x = ["(iw-iw/zoom)/2"] * 2 + [f"(iw-iw/zoom)*{p}", f"(iw-iw/zoom)*(1-{p})"]
    fade = f"fade=t=in:d=0.2,fade=t=out:st={frames / FPS - 0.2:.2f}:d=0.2"
    run("ffmpeg", "-y", "-v", "error", "-i", src, "-i", src.with_suffix(".png"), "-filter_complex",
        f"[0:v]zoompan=z='{z}':x='{x[n % 4]}':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS}[a];"
        f"[a][1:v]overlay=0:0:eof_action=repeat,{fade},format=yuv420p[v]",
        "-map", "[v]", "-frames:v", frames, "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-g", FPS * 2, "-threads", "2", dest)
    return dest


def pad_music(total):
    """A quiet generated drone, so there is no music licence to get wrong."""
    t = np.arange(int(total * RATE)) / RATE
    out = np.zeros_like(t)
    chords = [(110, 164.81, 220, 261.63), (98, 146.83, 196, 246.94), (87.31, 130.81, 174.61, 261.63), (82.41, 123.47, 164.81, 246.94)]
    span, over = 16.0, 5.0
    for k in range(int(total // span) + 1):
        a, b = int(k * span * RATE), min(int(((k + 1) * span + over) * RATE), len(t))
        if a >= b:
            break
        s = t[a:b] - k * span
        env = np.clip(s / over, 0, 1) * np.clip((span + over - s) / over, 0, 1)
        for j, f in enumerate(chords[k % 4]):
            out[a:b] += env * np.sin(2 * np.pi * f * s + j) * (0.9 + 0.1 * np.sin(2 * np.pi * (0.07 + .02 * j) * s)) / (j + 1.5)
    out *= np.clip(t / 4, 0, 1) * np.clip((total - t) / 5, 0, 1)
    return out / np.abs(out).max() * 0.022


def thumbnail(src, text, dest):
    """The subject on the right, three lines of text at most on the left."""
    pic = Image.open(src).convert("RGB")
    pic = ImageOps.fit(pic, (1280 if pic.width / pic.height > 1.3 else 820, 720), Image.LANCZOS, centering=(.5, .45))
    pic = ImageOps.autocontrast(ImageEnhance.Color(pic).enhance(1.2), cutoff=1)
    pic = ImageEnhance.Brightness(pic).enhance(1.12)
    im = Image.new("RGB", (1280, 720), (10, 9, 8))
    left = 1280 - pic.width
    im.paste(pic, (left, 0))
    # Solid dark up to `start`, clear from `end` on, so the text always reads.
    start, end = (left, left + 330) if left else (180, 860)
    ramp = np.clip((end - np.arange(1280)) / (end - start), 0, 1) ** 1.3 * (255 if left else 225)
    im.paste((10, 9, 8), (0, 0), Image.fromarray(np.tile(ramp.astype("uint8"), (720, 1))))
    d = ImageDraw.Draw(im)
    size = 132
    while True:
        f, lines = ImageFont.truetype(FONT, size), [""]
        for w in text.upper().split():
            if lines[-1] and d.textlength(lines[-1] + " " + w, font=f) > 660:
                lines.append(w)
            else:
                lines[-1] = (lines[-1] + " " + w).strip()
        if len(lines) <= 3 and max(d.textlength(x, font=f) for x in lines) <= 660:
            break
        size -= 3
    y = 360 - len(lines) * size * .6
    for i, line in enumerate(lines):
        d.text((48, y), line, font=f, fill=(255, 196, 77) if i == len(lines) - 1 else (255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
        y += size * 1.2
    im.save(dest, quality=93)


def only_thumbnail(slug):
    """The thumbnail alone, for a video that is already online."""
    import tempfile
    want = json.loads((HERE / "scripts" / f"{slug}.json").read_text())["thumbnail"]
    pack = json.loads((HERE / "research" / f"{slug}.json").read_text())
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        thumbnail(fetch(next(i for i in pack["images"] if i["file"] == want["image"]), d), want["text"], d / "t.jpg")
        return (d / "t.jpg").read_bytes()


def stamp(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


def main(slug, out):
    out = pathlib.Path(out)
    work = out / "work"
    work.mkdir(parents=True, exist_ok=True)
    script = json.loads((HERE / "scripts" / f"{slug}.json").read_text())
    pack = json.loads((HERE / "research" / f"{slug}.json").read_text())
    words = check(script, pack)
    info = {i["file"]: i for i in pack["images"]}
    used = list(dict.fromkeys([i for c in script["chapters"] for p in c["paragraphs"] for i in p["images"]] + [script["thumbnail"]["image"]]))
    cache = pathlib.Path(os.environ.get("IMAGE_CACHE", work / "images"))
    cache.mkdir(parents=True, exist_ok=True)
    files = {}
    for name in used:
        files[name] = fetch(info[name], cache)
        who = re.sub(r"\s+", " ", info[name]["author"])[:50] or "Unknown author"
        plate(files[name], work / f"{files[name].stem}.jpg", f"{who} / {info[name]['licence']}",
              whole=name.lower().endswith((".png", ".tif")))  # diagrams and scans must not lose their edges

    from kokoro_onnx import Kokoro
    k = pathlib.Path(os.environ["KOKORO_DIR"])
    tts = Kokoro(str(k / "kokoro-v1.0.onnx"), str(k / "voices-v1.0.bin"))
    audio, shots, marks, clock = [], [], [], 0.0

    def add(x):
        nonlocal clock
        audio.append(x)
        clock += len(x) / RATE

    for n, chapter in enumerate(script["chapters"], 1):
        marks.append((clock, chapter["title"]))
        # The first chapter opens straight on the story; later ones get a card.
        if n > 1:
            card = work / f"card{n}.jpg"
            title_card(files[chapter["paragraphs"][0]["images"][0]], card, f"PART {n}", chapter["title"])
            shots.append((card, clock, 3.0))
            add(np.zeros(3 * RATE))
        for p in chapter["paragraphs"]:
            start = clock
            for sentence in re.findall(r".+?(?:(?<!B\.C)(?<!C\.T)[.?!](?=\s|$)|$)", p["text"]):
                if sentence.strip():
                    x, rate = tts.create(sentence.strip(), voice=VOICE, speed=SPEED, lang="en-gb")
                    assert rate == RATE
                    add(np.concatenate([np.asarray(x).reshape(-1), np.zeros(int(.32 * RATE))]))
            add(np.zeros(int(.45 * RATE)))
            each = (clock - start) / len(p["images"])
            shots += [(work / f"{files[i].stem}.jpg", start + j * each, each) for j, i in enumerate(p["images"])]
    add(np.zeros(4 * RATE))
    path, start, length = shots[-1]
    shots[-1] = (path, start, length + 4)

    voice = np.concatenate(audio)
    sf.write(work / "mix.wav", voice / np.abs(voice).max() * .8 + pad_music(len(voice) / RATE)[:len(voice)], RATE)

    # Frame counts come from cumulative time, so rounding never drifts against the voice.
    jobs = []
    for n, (p, start, length) in enumerate(shots):
        jobs.append((p, work / f"s{n:04d}.mp4", round((start + length) * FPS) - round(start * FPS), n))
    with cf.ThreadPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        clips = list(pool.map(clip, jobs))
    (work / "list.txt").write_text("".join(f"file '{c.resolve()}'\n" for c in clips))
    run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", work / "list.txt", "-i", work / "mix.wav",
        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", out / "video.mp4")
    thumbnail(files[script["thumbnail"]["image"]], script["thumbnail"]["text"], out / "thumb.jpg")

    credits = [f"{info[n]['file'][5:]} - {info[n]['author'] or 'Unknown author'}, {info[n]['licence']}" for n in used]
    desc = "\n".join([script["summary"], "", "CHAPTERS", *[f"{stamp(s)} {t}" for s, t in marks], "",
                      "SOURCES", *[f"{a['title']}: {a['url']}" for a in pack["articles"]], "",
                      "The script is based on the articles above (Wikipedia contributors, CC BY-SA 4.0). It was written with AI assistance and is read by a synthetic voice.",
                      "", "IMAGES (Wikimedia Commons; cropped and animated)", *credits])
    if len(desc.encode()) > 4900:
        sys.exit("SCRIPT REJECTED: description over the YouTube limit; use fewer images")
    got, want = seconds(out / "video.mp4"), len(voice) / RATE
    streams = run("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height", "-of", "csv=p=0", out / "video.mp4").split()
    if abs(got - want) > 1 or got < 300 or f"video,{W},{H}" not in streams or "audio" not in streams:
        sys.exit(f"RENDER REJECTED: {got:.1f}s, wanted {want:.1f}s, streams {streams}")
    (out / "meta.json").write_text(json.dumps({"slug": slug, "title": script["title"], "description": desc, "tags": script["tags"],
                                               "seconds": round(got, 1), "words": words, "shots": len(shots)}, ensure_ascii=False, indent=1))
    print(f"OK {slug}: {got / 60:.1f} min, {words} words, {len(shots)} shots")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
