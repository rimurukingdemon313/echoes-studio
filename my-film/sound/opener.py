"""The narrator says one line over the first second of a wordless short. Run after its score: python sound/opener.py <slug>

Why: in the first watch numbers (26 and 27 December) about half the people stayed for shorts that begin with a voice, and only a third for wordless ones, although
those who stayed watched the wordless ones two or three times. The lines are in voice/openers.json; about half of the waiting wordless shorts have one, so the two can be compared.
A short without a line, or one whose line is not recorded yet, keeps its score as it is.
"""
import json, pathlib, subprocess, sys, wave
import numpy as np

HERE = pathlib.Path(__file__).parent.parent


def pauses(pcm, sr):
    """The silences of the recording, as (middle, length) in seconds."""
    n = sr // 100; quiet = np.array([np.abs(pcm[i:i + n]).max() for i in range(0, len(pcm) - n, n)]) < .03 * np.abs(pcm).max()
    edge = np.flatnonzero(np.diff(np.r_[0, quiet.astype(int), 0])); return [((a + b) / 200, (b - a) / 100) for a, b in zip(edge[::2], edge[1::2]) if b - a >= 15]


def border(quiet, end, start):
    """Where one line ends and the next begins: the longest silence near the place the word timings give, which can be half a word off."""
    at = (end + start) / 2; near = [(l, m) for m, l in quiet if abs(m - at) < .75]; assert near, f"no silence near {at:.2f} s"; return max(near)[1]


def cut(pcm, sr, a, b):
    """One line without its silences. A pause inside it shrinks to a tenth of a second: the first second has no time for silence. A long line is said quicker."""
    x = pcm[int(sr * a):int(sr * b)]; n = sr // 100; loud = np.array([np.abs(x[i:i + n]).max() for i in range(0, len(x) - n, n)]) > .03 * np.abs(x).max(); keep = np.zeros(len(loud) + 7, bool)
    for j in np.flatnonzero(loud): keep[max(0, j - 2):j + 7] = True
    x = np.concatenate([x[j * n:(j + 1) * n] for j in np.flatnonzero(keep)]); fast = min(1.3, max(1.08, len(x) / sr / 2.1))
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"atempo={fast:.3f}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
    x[:n // 2] *= np.linspace(0, 1, n // 2); x[-2 * n:] *= np.linspace(1, 0, 2 * n); return x / np.abs(x).max()


def mix(music, voice, sr, at=.05, duck=.36):
    """The music steps back while the voice speaks and comes back in a third of a second. Never louder than it was allowed to be."""
    out, a, n, back = music.copy(), int(at * sr), len(voice), sr // 3; assert a + n + back < len(out), "the line is longer than the short"
    g = np.ones(len(out)); g[:a + n] = duck; g[a + n:a + n + back] = np.linspace(duck, 1, back); out *= g[:, None]; out[a:a + n] += .8 * voice[:, None]
    return out * min(1, .86 / np.abs(out).max())


def main(slug, voice=HERE / "voice", public=HERE / "public"):
    want = json.loads((voice / "openers.json").read_text())["slugs"]; times = voice / "openers.times.json"
    if slug not in want: return print("no opening line for", slug)
    if not times.exists(): return print("::warning::the opening lines are not recorded yet, so", slug, "starts without one")
    e = next(e for e in json.loads((HERE / "films/queue.json").read_text()) if e["slug"] == slug); path = public / f"{e['audio']}.wav"
    with wave.open(str(path)) as w: sr, ch, p = w.getframerate(), w.getnchannels(), np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()) / 32768
    pcm = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", voice / "openers.m4a", "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    L, i, quiet = json.loads(times.read_text())["lines"], want.index(slug), pauses(pcm, sr)
    x = cut(pcm, sr, border(quiet, L[i - 1][1], L[i][0]) if i else 0, border(quiet, L[i][1], L[i + 1][0]) if i + 1 < len(L) else len(pcm) / sr); assert .6 < len(x) / sr < 3, len(x) / sr
    with wave.open(str(path), "wb") as w: w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix(p, x, sr) * 32767).astype(np.int16).tobytes())
    print(f"{slug}: opening line of {len(x) / sr:.2f} s mixed in")


if __name__ == "__main__": main(sys.argv[1])
