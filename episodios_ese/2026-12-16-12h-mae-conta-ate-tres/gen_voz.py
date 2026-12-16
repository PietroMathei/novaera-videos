"""Gera as vozes grátis (Edge TTS) com o tempo de cada palavra. Uso: python3 gen_voz.py [pasta_do_episodio]"""
import certifi; certifi.where = lambda: '/root/.ccr/ca-bundle.crt'
import asyncio, edge_tts, json, subprocess, os, sys, importlib.util
EP = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__))
spec = importlib.util.spec_from_file_location('roteiro', os.path.join(EP, 'roteiro.py')); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
VO = os.path.join(EP, 'vo'); os.makedirs(VO, exist_ok=True)

async def one(i, spk, txt):
    v, r, p = R.VOICES[spk]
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
    for i, (spk, txt, gap) in enumerate(R.LINES):
        for tent in range(3):
            try:
                w = await one(i, spk, txt); break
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
