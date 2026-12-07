import certifi; certifi.where=lambda: '/root/.ccr/ca-bundle.crt'
import asyncio, edge_tts, json, subprocess, os
from roteiro import LINES, VOICES
os.makedirs('vo', exist_ok=True)
async def one(i, spk, txt):
    v, r, p = VOICES[spk]
    c = edge_tts.Communicate(txt.replace('"',''), v, rate=r, pitch=p, boundary="WordBoundary")
    words = []
    with open(f'vo/{i:02d}.mp3', 'wb') as f:
        async for m in c.stream():
            if m["type"] == "audio": f.write(m["data"])
            elif m["type"] == "WordBoundary":
                words.append([m["text"], m["offset"]/1e7, (m["offset"]+m["duration"])/1e7])
    return words
async def main():
    out = []
    for i, (spk, txt, gap) in enumerate(LINES):
        w = await one(i, spk, txt)
        out.append(dict(i=i, spk=spk, text=txt, gap=gap, words=w))
    json.dump(out, open('vo/words.json','w'), ensure_ascii=False)
asyncio.run(main())
