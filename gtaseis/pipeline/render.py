import json, sys, os, subprocess, re, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# usage: render.py <workdir> <blocks.json dir> <imgmap.json|inline> <mode long|short> <out.mp4>
work, ttsdir, mode, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
IMG = '/home/claude/gtav/img'
F = '/home/claude/fonts/'
SFX = '/home/claude/gtav/sfx/'
FPS = 30
W, H = (1920, 1080) if mode == 'long' else (1080, 1920)
GAP = 0.35 if mode == 'long' else 0.12
random.seed(7)

blocks = json.load(open(f'{ttsdir}/blocks.json'))
if mode == 'long':
    imap = json.load(open(f'{work}/imgmap.json'))
else:
    imap = [b['tags'] for b in blocks]

def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))

# ---- audio timeline
starts, t = [], 0.25
for i, b in enumerate(blocks):
    d = dur(f'{ttsdir}/b{i:02d}.mp3')
    starts.append(t); b['dur'] = d; t += d + GAP
TOTAL = t + (1.0 if mode == 'long' else 0.4)

# ---- shots
shots = []  # (t0,t1,img)
for i, b in enumerate(blocks):
    t0 = starts[i]; t1 = starts[i + 1] if i + 1 < len(blocks) else TOTAL
    ims = imap[i]
    if mode == 'short':  # ~1.8s per cut, cycle images
        n = max(len(ims), int(round((t1 - t0) / 1.8)))
    else:
        n = max(len(ims), int(round((t1 - t0) / 3.2)))
    seq = [ims[k % len(ims)] for k in range(n)]
    for k in range(n):
        shots.append((t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n, seq[k], i, k))
if mode == 'long':
    shots[0] = (0, shots[0][1], *shots[0][2:])
else:
    shots[0] = (0, shots[0][1], *shots[0][2:])

ZW, ZH = int(W * 1.12), int(H * 1.12)
cache = {}
def base(img):
    if img in cache: return cache[img]
    im = Image.open(f'{IMG}/{img}.jpg').convert('RGB')
    bg = im.copy(); r = max(ZW / bg.width, ZH / bg.height)
    bg = bg.resize((int(bg.width * r) + 1, int(bg.height * r) + 1)).filter(ImageFilter.GaussianBlur(40))
    bg = bg.crop(((bg.width - ZW) // 2, (bg.height - ZH) // 2, (bg.width - ZW) // 2 + ZW, (bg.height - ZH) // 2 + ZH))
    bg = Image.eval(bg, lambda v: int(v * 0.55))
    if mode == 'long':
        r = min(ZW / im.width, ZH / im.height)
        if im.width / im.height > 1.6: r = max(ZW / im.width, ZH / im.height)  # fill widescreen
    else:
        r = max(ZW / im.width, ZH * 0.58 / im.height)
        if im.height * r > ZH * 0.75: r = ZH * 0.75 / im.height
    fg = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    if fg.width > ZW: cx = (fg.width - ZW) // 2; fg = fg.crop((cx, 0, cx + ZW, fg.height))
    bg.paste(fg, ((ZW - fg.width) // 2, (ZH - fg.height) // 2 - (0 if mode == 'long' else int(ZH * 0.06))))
    cache[img] = bg
    if len(cache) > 12: cache.pop(next(iter(cache)))
    return bg

# ---- captions
words = []
for i, b in enumerate(blocks):
    for a, c, w in b['words']:
        words.append([starts[i] + a, starts[i] + c, w])
if mode == 'long':
    caps, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 4 or re.search(r'[.,!?:]$', w[2]):
            caps.append([cur[0][0], cur[-1][1], ' '.join(x[2] for x in cur)]); cur = []
    if cur: caps.append([cur[0][0], cur[-1][1], ' '.join(x[2] for x in cur)])
    for k in range(len(caps) - 1):
        caps[k][1] = min(max(caps[k][1] + 0.25, caps[k][1]), caps[k + 1][0])
else:
    caps = [[w[0], w[1], re.sub(r'[,.!?:]', '', w[2]).upper()] for w in words]
    for k in range(len(caps) - 1):
        caps[k][1] = caps[k + 1][0] if caps[k + 1][0] - caps[k][1] < 0.4 else caps[k][1] + 0.15

capfont = ImageFont.truetype(F + ('MontXB.ttf' if mode == 'long' else 'MontBlackIt.ttf'), 58 if mode == 'long' else 95)
capimg = {}
def cap_layer(txt):
    if txt in capimg: return capimg[txt]
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    bb = d.textbbox((0, 0), txt, font=capfont)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    if mode == 'long':
        im = Image.new('RGBA', (tw + 40, th + 40), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        dd.text((20 - bb[0], 20 - bb[1]), txt, font=capfont, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
    else:
        pad = 26
        im = Image.new('RGBA', (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        dd.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 28, fill=(0, 0, 0, 140))
        dd.text((pad - bb[0], pad - bb[1]), txt, font=capfont, fill=(242, 194, 27))
        sx = int(im.width * 0.92); im = im.resize((sx, im.height))
    capimg[txt] = im
    if len(capimg) > 50: capimg.pop(next(iter(capimg)))
    return im

# watermark
wf = ImageFont.truetype(F + 'PressStart.ttf', 22 if mode == 'long' else 30)
d = ImageDraw.Draw(Image.new('RGBA', (1, 1))); bb = d.textbbox((0, 0), '@gtaseis.clips', font=wf)
wm = Image.new('RGBA', (bb[2] + 20, bb[3] + 20), (0, 0, 0, 0))
ImageDraw.Draw(wm).text((10, 10), '@gtaseis.clips', font=wf, fill=(255, 255, 255, 230), stroke_width=3, stroke_fill=(0, 0, 0))
wmpos = (W - wm.width - 30, 30) if mode == 'long' else ((W - wm.width) // 2, int(H * 0.955) - wm.height // 2)

# title card (long intro)
title = None
if mode == 'long':
    tf = ImageFont.truetype(F + 'Pricedown.otf', 150); tf2 = ImageFont.truetype(F + 'Pricedown.otf', 230)
    title = Image.new('RGBA', (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(title)
    for txt, fnt, y, col in [('A HISTORIA DO', tf, 330, (255, 255, 255)), ('GTA V', tf2, 480, (242, 194, 27))]:
        bb = td.textbbox((0, 0), txt, font=fnt)
        td.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y), txt, font=fnt, fill=col, stroke_width=10, stroke_fill=(0, 0, 0))

flash_times = [starts[i] for i in range(1, len(blocks))]
if mode == 'short':
    # strong flash on the reveal block
    flash_times = [starts[i] for i in range(1, len(blocks))]

# ---- video encode
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22' if mode == 'long' else '20', '-pix_fmt', 'yuv420p', f'{work}/_video.mp4'], stdin=subprocess.PIPE)
N = int(TOTAL * FPS); si = 0; ci = 0
for fr in range(N):
    t = fr / FPS
    while si + 1 < len(shots) and t >= shots[si + 1][0]: si += 1
    t0, t1, img, bi, k = shots[si]
    p = (t - t0) / max(0.01, t1 - t0)
    b = base(img)
    direction = (si % 4)
    z = 1.0 + 0.10 * (p if direction % 2 == 0 else 1 - p)  # zoom in / out
    cw, ch = int(ZW / (1.12 * z) * 1.0), int(ZH / (1.12 * z))
    cw, ch = min(cw * 112 // 100, ZW), min(ch * 112 // 100, ZH)
    cw, ch = int(W / z * 1.0), int(H / z)
    cw, ch = min(int(cw * 1.12 / 1.0), ZW), min(int(ch * 1.12), ZH)
    cw, ch = int(ZW / z), int(ZH / z)
    pan = (p - 0.5) * (ZW - cw) * (0.6 if direction >= 2 else -0.6)
    x = int((ZW - cw) / 2 + pan); y = (ZH - ch) // 2
    frame = b.crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR).convert('RGBA')
    if title is not None and t < 3.2:
        a = 1.0 if t < 2.6 else max(0, 1 - (t - 2.6) / 0.6)
        tl = title if a >= 1 else Image.eval(title, lambda v: v)  # alpha handled below
        if a < 1:
            tl = title.copy(); tl.putalpha(title.getchannel('A').point(lambda v: int(v * a)))
        frame.alpha_composite(tl)
    # caption
    while ci < len(caps) and caps[ci][1] <= t: ci += 1
    if ci < len(caps) and caps[ci][0] <= t < caps[ci][1] and not (title is not None and t < 3.2):
        cl = cap_layer(caps[ci][2])
        if mode == 'short':
            age = t - caps[ci][0]
            if age < 0.1:
                s = 0.85 + 1.5 * age; cl = cl.resize((max(1, int(cl.width * s)), max(1, int(cl.height * s))))
            pos = ((W - cl.width) // 2, int(H * 0.72) - cl.height // 2)
        else:
            pos = ((W - cl.width) // 2, H - 150 - cl.height // 2)
        frame.alpha_composite(cl, pos)
    frame.alpha_composite(wm, wmpos)
    arr = np.asarray(frame.convert('RGB'))
    # flashes
    for ft in flash_times:
        dt = t - ft
        if 0 <= dt < 3 / FPS:
            arr = (arr * 0.2 + 255 * 0.8).astype(np.uint8)
    ff.stdin.write(arr.tobytes())
ff.stdin.close(); ff.wait()

# ---- audio mix
inputs, filt = [], []
for i in range(len(blocks)):
    inputs += ['-i', f'{ttsdir}/b{i:02d}.mp3']
    filt.append(f'[{i}:a]adelay={int(starts[i]*1000)}|{int(starts[i]*1000)},aresample=44100[v{i}]')
n = len(blocks)
sfx = []
for k, ft in enumerate(flash_times):
    inputs += ['-i', SFX + 'dragon-studio-simple-whoosh-382724.mp3']
    sfx.append((n + k, max(0, ft - 0.15), 0.5))
inputs += ['-i', SFX + 'universfield-cinematic-impact-boom-05-352465.mp3']
sfx.append((n + len(flash_times), 0.0, 0.6))
for idx, st, vol in sfx:
    filt.append(f'[{idx}:a]volume={vol},adelay={int(st*1000)}|{int(st*1000)},aresample=44100[s{idx}]')
mix = ''.join(f'[v{i}]' for i in range(n)) + ''.join(f'[s{idx}]' for idx, _, _ in sfx)
filt.append(f'{mix}amix=inputs={n+len(sfx)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]')
subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-i', f'{work}/_video.mp4', '-filter_complex', ';'.join(filt),
                       '-map', f'{n+len(sfx)}:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-ac', '2', '-t', f'{TOTAL:.2f}', '-movflags', '+faststart', out])
print('ok', TOTAL, len(shots))
