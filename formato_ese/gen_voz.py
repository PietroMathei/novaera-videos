"""Gera as vozes grátis (Edge TTS) com o tempo de cada palavra. Uso: python3 gen_voz.py [pasta_do_episodio]
Cada fala em LINES pode ter um 4º campo opcional com ajuste de ritmo só daquela fala, somado à voz do papel:
  ("pipo", "Corri pro quintal dele.", 0.4, "lento")   # emoção / revelação / lição: mais devagar e um pouco mais grave
  ("pipo", "E aí, do nada...", 0.3, "rapido")          # correria, piada, susto: mais rápido
Valores: "lento" (rate -9%, pitch -3Hz), "rapido" (rate +9%), ou um dict {"rate": "-5%", "pitch": "+2Hz"}."""
import certifi; certifi.where = lambda: '/root/.ccr/ca-bundle.crt'
import asyncio, edge_tts, json, subprocess, os, sys, importlib.util
EP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__))
spec = importlib.util.spec_from_file_location('roteiro', os.path.join(EP, 'roteiro.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
VO = os.path.join(EP, 'vo'); os.makedirs(VO, exist_ok=True)

MOOD = {'lento': {'rate': -9, 'pitch': -3}, 'rapido': {'rate': 9, 'pitch': 0}}
def _num(x): return int(str(x).replace('%', '').replace('Hz', '').replace('+', '') or 0)
def prosodia(spk, mood=None):
    v, r, p = R.VOICES[spk]
    if mood:
        m = MOOD.get(mood, {}) if isinstance(mood, str) else {k: _num(x) for k, x in mood.items()}
        r = f"{_num(r) + m.get('rate', 0):+d}%"; p = f"{_num(p) + m.get('pitch', 0):+d}Hz"
    return v, r, p

async def one(i, spk, txt, mood=None):
    v, r, p = prosodia(spk, mood)
    c = edge_tts.Communicate(txt.replace('"', ''), v, rate=r, pitch=p, boundary="WordBoundary")
    words = []
    with open(f'{VO}/{i:02d}.mp3', 'wb') as f:
        async for m in c.stream():
            if m["type"] == "audio": f.write(m["data"])
            elif m["type"] == "WordBoundary":
                words.append([m["text"], m["offset"] / 1e7, (m["offset"] + m["duration"]) / 1e7])
    return words

async def main():
    out = []
    for i, L in enumerate(R.LINES):
        spk, txt, gap = L[:3]; mood = L[3] if len(L) > 3 else None
        for tent in range(3):
            try:
                w = await one(i, spk, txt, mood); break
            except Exception as e:
                print('retry', i, e); await asyncio.sleep(2)
        wav = f'{VO}/{i:02d}.wav'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{VO}/{i:02d}.mp3', '-ar', '48000', '-ac', '1', wav], check=True)
        dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav]))
        speech_end = min(dur, (w[-1][2] if w else dur) + 0.06)
        out.append(dict(i=i, spk=spk, text=txt, gap=gap, words=w, dur=dur, speech_end=speech_end))
    json.dump(out, open(f'{VO}/words.json', 'w'), ensure_ascii=False, indent=0)
    print('voz ok', sum(x['speech_end'] + x['gap'] for x in out))
asyncio.run(main())
