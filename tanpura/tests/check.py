"""Pitch, decay, buzz, stability and level of tanpura.lib. Needs numpy. Run by `make check`.
check.py PART: string-RATE, strong, tone or drone-RATE, which can run at the same time"""
import os, subprocess, sys
import numpy as np

failed = 0
part, _, only = sys.argv[1].partition("-")
rates = [int(only)] if only else []

def stiff(f):
    """As in `tanpura`"""
    return min(0.55, 0.36 * (130.81 / f) ** 0.5)

def check(ok, text):
    global failed
    failed += not ok
    print("ok  " if ok else "FAIL", text)

def render(what, seconds, rate, **values):
    out = f"build/check-{os.getpid()}.f32"
    subprocess.run([f"build/{what}", out, str(seconds), str(rate)] + [f"{k}={v}" for k, v in values.items()],
                   check=True, capture_output=True)
    x = np.fromfile(out, "f4").astype(float)
    os.remove(out)
    return x.reshape(-1, {"tanpura": 2, "body": 4}.get(what, 1)).squeeze()

def partial(x, rate, f, t, length=0.5):
    """Level in dB and exact frequency of the partial near f at time t"""
    s = x[int(t * rate):int((t + length) * rate)]
    s = s * np.hanning(len(s))
    n = 8 * len(s)
    X, F = np.abs(np.fft.rfft(s, n)), np.fft.rfftfreq(n, 1 / rate)
    near = np.flatnonzero(np.abs(F - f) < 0.03 * f)
    i = near[X[near].argmax()]
    a, b, c = np.log(X[i - 1:i + 2] + 1e-30)
    return 20 * np.log10(X[i] + 1e-30), (i + 0.5 * (a - c) / (a - 2 * b + c)) * rate / n

def band(x, rate, t, lo, hi, length=0.2):
    """Level of lo to hi Hz in dB"""
    s = x[int(t * rate):int((t + length) * rate)]
    P = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2
    F = np.fft.rfftfreq(len(s), 1 / rate)
    return 10 * np.log10(P[(F >= lo) & (F < hi)].sum() + 1e-30)

def high(x, rate, t):
    """Energy above 3 kHz against all, in dB"""
    s = x[int(t * rate):int((t + 0.2) * rate)]
    P = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2
    F = np.fft.rfftfreq(len(s), 1 / rate)
    return 10 * np.log10(P[F > 3000].sum() / P.sum())

for rate in rates if part == "string" else []:
    for f in (65.41, 98.0, 130.81, 261.63):
        plain = render("string", 5, rate, freq=f, jawari=0, stiff=stiff(f), trig=1)
        buzz = render("string", 5, rate, freq=f, stiff=stiff(f), trig=1)
        cents = [1200 * np.log2(partial(x, rate, f, 1)[1] / f) for x in (plain, buzz)]
        check(max(map(abs, cents)) < 1.5, f"{rate} Hz, {f} Hz: pitch {cents[0]:+.2f} cents plain, {cents[1]:+.2f} with jawari")
        t60 = 60 * 3 / (partial(plain, rate, f, 1)[0] - partial(plain, rate, f, 4)[0])
        check(16 < t60 < 21, f"{rate} Hz, {f} Hz: T60 {t60:.1f} s of 20")
        k = round(5000 / f)
        # the stiffness moves the partial, so take the strongest near it
        slope = (partial(plain, rate, k * f, 0.5, 0.25)[0] - partial(plain, rate, k * f, 1.5, 0.25)[0])
        check(2.5 < 60 / slope < 6, f"{rate} Hz, {f} Hz: T60 at 5 kHz {60 / slope:.1f} s of 5")
        gain = high(buzz, rate, 0.5) - high(plain, rate, 0.5)
        # least at a high pitch and a low rate, where the bridge is only a few points
        check(gain > 4, f"{rate} Hz, {f} Hz: {gain:.0f} dB more above 3 kHz with jawari")

for rate in rates if part == "string" else []:
    for f in (98.0, 130.81):
        x = render("string", 4, rate, freq=f, stiff=stiff(f), soft=1.2 * f, trig=1)
        early = band(x, rate, 0.3, 2000, 5000)
        late = max(band(x, rate, t, 2000, 5000) for t in (1, 2, 3))
        check(late - early > 10, f"{rate} Hz, {f} Hz: the buzz grows after the stroke, {late - early:.1f} dB in 2-5 kHz")

for thread in (0.0005, 0.00175, 0.005) if part == "strong" else []:
    for gain in (0.1, 2):
        x = render("string", 20, 48000, freq=65.41, thread=thread, gain=gain, t60=60, trig=1)
        early, late = np.abs(x[:96000]).max(), np.abs(x[-96000:]).max()
        check(np.isfinite(x).all() and late < early, f"thread {thread}, gain {gain}: {early:.2f} at first, {late:.4f} at 20 s")

for rate in rates if part == "drone" else []:
    for sa in (43, 49, 60):
        for jawari in (0, 0.5, 1):
            x = render("tanpura", 15, rate, Play=1, Sa=sa, Jawari=jawari)
            peak = 20 * np.log10(np.abs(x).max())
            # a plain string with a soft pluck is almost only the fundamental, and quiet
            floor = -32 if jawari == 0 else -20
            check(np.isfinite(x).all() and floor < peak < 0 and abs(x.mean()) < 1e-3, f"{rate} Hz, sa {sa}, jawari {jawari}: drone peak {peak:.1f} dB")
        x = render("tanpura", 15, rate, Play=1, Sa=sa, Bridge=1)
        peak = 20 * np.log10(np.abs(x).max())
        check(np.isfinite(x).all() and -20 < peak < 0 and abs(x.mean()) < 1e-3, f"{rate} Hz, sa {sa}, bridge 1: drone peak {peak:.1f} dB")
def bands(rate, sa):
    x = render("tanpura", 18, rate, Play=1, Sa=sa)[4 * rate:, 0]
    P, F = np.abs(np.fft.rfft(x)) ** 2, np.fft.rfftfreq(len(x), 1 / rate)
    edges = (50, 250, 500, 900, 1300, 2400, 4000, 6000, 12000)
    return np.array([10 * np.log10(P[(F >= a) & (F < b)].sum() / P.sum()) for a, b in zip(edges, edges[1:])])

for sa in (43, 48, 60) if part == "tone" else []:
    reference = bands(48000, sa)
    for rate, limit in ((44100, 2), (96000, 2)):
        off = np.abs(bands(rate, sa) - reference).max()
        check(off < limit, f"sa {sa}: bands at {rate} Hz within {off:.1f} dB of 48000 Hz")

if part == "strong":
    both, mono, left, right = render("body", 1, 48000).T
    off = 10 * np.log10(((both - mono) ** 2).sum() / (mono ** 2).sum() + 1e-20)
    check(off < -80, f"the two sides add up to mono: {off:.0f} dB off")
    width = 10 * np.log10(((left - right) ** 2).sum() / ((left + right) ** 2).sum())
    check(-16 < width < -6, f"width of the body: {width:.1f} dB")
    x = render("tanpura", 20, 48000, Play=1, Sa=48)[4 * 48000:, 0]
    level = 20 * np.log10([x[i:i + 1920].std() for i in range(0, len(x) - 1920, 960)])
    jump = (level[2:] - level[:-2]).max()
    check(jump < 3.5, f"strokes start gently: {jump:.1f} dB in 40 ms at most")
    x = render("tanpura", 5, 48000)
    check(np.abs(x).max() == 0, "silent until played")
sys.exit(failed > 0)
