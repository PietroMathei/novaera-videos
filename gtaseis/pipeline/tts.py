import os, certifi; certifi.where=lambda: os.path.expanduser("~/.ccr/ca-bundle.crt")
import asyncio, edge_tts, json, re, sys
src, outdir = sys.argv[1], sys.argv[2]
s=open(src).read()
blocks=re.findall(r'^## \[(.*?)\]\n(.*?)(?=^## |\Z)', s, flags=re.M|re.S)
async def one(i,tags,text):
    c=edge_tts.Communicate(text.strip(),"pt-BR-AntonioNeural",rate=os.environ.get("RATE","+30%"),boundary="WordBoundary")
    words=[]
    with open(f"{outdir}/b{i:02d}.mp3","wb") as f:
        async for ch in c.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"]=="WordBoundary": words.append([ch["offset"]/1e7,(ch["offset"]+ch["duration"])/1e7,ch["text"]])
    return {"i":i,"tags":tags.split("|"),"text":text.strip(),"words":words}
async def main():
    res=[]
    for i,(t,x) in enumerate(blocks): res.append(await one(i,t,x))
    json.dump(res,open(f"{outdir}/blocks.json","w"),ensure_ascii=False,indent=1)
asyncio.run(main())
