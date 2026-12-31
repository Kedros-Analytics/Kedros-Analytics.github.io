"""Stage 1: narration. Writes <build>/timeline.json, <build>/speech.npy and mouth movements."""
import html, json, os, re, subprocess, tempfile, wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt

from screenplay import IPA, SCENES, SPEAKERS

HERE = Path(__file__).resolve().parent
BUILD = Path(os.environ.get("ODYSSEY_BUILD", Path(tempfile.gettempdir()) / "odyssey-build"))
SR, FPS = 44100, 24
CARD = 4.6                      # seconds a chapter card is on screen
GAP = .38                       # normal silence after a line


def ssml(text, voice, rate, pitch):
    lang = "el-GR" if voice == "Stefanos" else "en-US"
    t = html.escape(text, quote=False).replace("café", "cafe")
    for name, ph in IPA.items():
        t = re.sub(rf"\b{name}\b", f'<phoneme alphabet="ipa" ph="{ph}">{name}</phoneme>', t)
    return (f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{lang}">'
            f'<prosody rate="{rate:+d}%" pitch="{pitch:+d}%">{t}</prosody></speak>')


def load(path):
    with wave.open(str(path)) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)[::ch] / 32768
    loud = np.flatnonzero(np.abs(a) > .008)
    a = a[max(0, loud[0] - sr // 100):loud[-1] + sr // 25]
    g = np.gcd(SR, sr)
    a = resample_poly(a, SR // g, sr // g)
    return a / np.abs(a).max()


def band(x, lo=None, hi=None):
    if lo:
        x = sosfilt(butter(2, lo, "high", fs=SR, output="sos"), x)
    if hi:
        x = sosfilt(butter(2, hi, "low", fs=SR, output="sos"), x)
    return x


def room(seconds, seed, dark=5000):
    """Stereo impulse response: decaying filtered noise."""
    n = int(seconds * SR)
    rng = np.random.default_rng(seed)
    ir = np.stack([band(rng.standard_normal(n), 180, dark) for _ in range(2)], 1)
    ir *= np.exp(-np.arange(n) / SR * 6.9 / seconds)[:, None]
    return ir / np.sqrt((ir ** 2).sum(0))


def wet(x, seconds, amount, seed=1, dark=5000):
    tail = np.concatenate([x, np.zeros(int(seconds * SR))])
    ir = room(seconds, seed, dark)
    rev = np.stack([fftconvolve(tail, ir[:, c])[:len(tail)] for c in (0, 1)], 1)
    return tail[:, None] * (1 - amount * .35) + rev * amount


def slow(x, factor):
    n = int(len(x) * factor)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)


def warm(x):
    """A little body below 250 Hz, and less of the synthetic fizz at the top."""
    return band(x + .35 * band(x, None, 250), 70, 7600)


def effect(name, parts):
    x = parts[0]
    if name == "narrator":
        return wet(warm(slow(x, 1.04)), .7, .07)
    if name == "giant":
        x = slow(x, 1.12)
        return wet(band(np.tanh(1.2 * x) + .4 * band(x, None, 200), 50, 7000), 2.2, .10, 3, 2500)
    if name == "goddess":
        late = np.concatenate([np.zeros(int(.021 * SR)), x])[:len(x)]
        return wet(warm(x) + .08 * late, 1.5, .09, 5, 8000)
    if name == "hall":
        return wet(warm(slow(x, 1.05)), 1.7, .13, 7)
    if name == "ghost":
        return wet(band(x, 180, 6500), 2.8, .17, 9, 3500)
    if name == "sirens":                       # three pitches, slightly apart
        n = max(len(p) for p in parts)
        out = np.zeros((n + int(2.4 * SR), 2))
        for i, (p, pan) in enumerate(zip(parts, (.5, .15, .85))):
            w = wet(p, 2.4, .13, 11 + i, 9000) * (1, .38, .38)[i]
            at = int(i * .012 * SR)
            m = min(len(w), len(out) - at)
            out[at:at + m] += w[:m] * [1 - pan, pan]
        return out
    return wet(warm(x), .5, .05)


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    jobs, index = [], []
    for sc in SCENES:
        for k, (cue, who, text, opt) in enumerate(sc["lines"]):
            if who is None:
                continue
            _, voice, rate, pitch, fx = SPEAKERS[who]
            pitches = [pitch, pitch + 26, pitch - 18] if fx == "sirens" else [pitch]
            paths = []
            for i, pt in enumerate(pitches):
                p = BUILD / f"{sc['id']}_{k:02d}_{i}.wav"
                jobs.append(dict(voice=voice, ssml=ssml(opt.get("say", text), voice, rate, pt), path=str(p)))
                paths.append(p)
            index.append((sc["id"], k, paths))
    # four independent batches at the same time
    procs = []
    for b in range(4):
        jf = BUILD / f"jobs{b}.json"
        jf.write_text(json.dumps(jobs[b::4]), encoding="utf-8")
        procs.append(subprocess.Popen(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                                       str(HERE / "speak.ps1"), str(jf)]))
    if any(p.wait() for p in procs):
        raise SystemExit("speech synthesis failed")
    clips = {(s, k): paths for s, k, paths in index}

    timeline, placed, at = [], [], 0.0
    for sc in SCENES:
        t = CARD + .5 if sc["card"] else .4
        lines = []
        for k, (cue, who, text, opt) in enumerate(sc["lines"]):
            t += opt.get("pre", 0)
            if who is None:
                lines.append(dict(cue=cue, who=None, text="", a=t, b=t + opt["hold"], mouth=[]))
                t += opt["hold"]
                continue
            fx = SPEAKERS[who][4]
            y = effect(fx, [load(p) for p in clips[sc["id"], k]])
            dry = {"giant": 2.2, "goddess": 1.5, "hall": 1.7, "ghost": 2.8, "sirens": 2.4, "narrator": .7}.get(fx, .5)
            speech = len(y) / SR - dry
            loud = np.sqrt(np.mean(y[:int(speech * SR)] ** 2))
            y *= .115 / loud
            env = np.abs(y[:int(speech * SR)]).max(1)
            hop = SR // FPS
            mouth = [round(float(min(1, env[i:i + hop].mean() / .12)), 2) for i in range(0, len(env), hop)]
            lines.append(dict(cue=cue, who=who, text=text, a=round(t, 3), b=round(t + speech, 3), mouth=mouth))
            placed.append((at + t, y))
            t += speech + GAP + opt.get("post", 0)
        dur = np.ceil((t + .5) * FPS) / FPS
        timeline.append(dict(id=sc["id"], card=sc["card"], mood=sc["mood"], start=round(at, 4), dur=float(dur), lines=lines))
        at += dur
    track = np.zeros((int(at * SR) + SR, 2), np.float32)
    for t0, y in placed:
        i = int(t0 * SR)
        n = min(len(y), len(track) - i)
        track[i:i + n] += y[:n].astype(np.float32)
    np.save(BUILD / "speech.npy", track)
    (BUILD / "timeline.json").write_text(json.dumps(dict(total=at, scenes=timeline)), encoding="utf-8")
    for s in timeline:
        print(f"{s['id']:9s} {s['dur']:6.1f}s")
    print(f"total {at / 60:.2f} min, peak {np.abs(track).max():.2f}")


if __name__ == "__main__":
    main()
