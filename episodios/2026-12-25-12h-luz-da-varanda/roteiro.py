import re, os
TITLE='A LUZ DA VARANDA'; WORD=''; HOOK='Oito anos com a mesma luz acesa… por causa de uma promessa.'
_R={'PIPO':'pipo','VÓ':'vo','HOMEM':'homem','PAI':'pai'}; _L={5, 7, 16, 17, 18, 19, 21, 23, 24, 25, 26, 27}      # falas de emoção: pausa maior depois
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','roteiros','2512-12.md')
LINES=[(_R[b],c.strip(),{21: 0.9, 25: 1.0, 27: 0.9, 29: 0.7, 18: 0.8}.get(int(a),0.6 if int(a) in _L else 0.42)) for a,b,c in re.findall(r'^(\d+)\. \*\*(.+?):\*\* (.+)$',open(_p).read(),re.M)]
VOICES={'pipo':('pt-BR-AntonioNeural','+5%','+0Hz'),'vo':('pt-BR-FranciscaNeural','-8%','-12Hz'),'homem':('pt-BR-AntonioNeural','-6%','-22Hz'),'pai':('pt-BR-AntonioNeural','-6%','-22Hz')}
KEYWORDS='luz varanda apaga último filho casa acesa oito anos chuva ninho passarinho apagar dormir falta davi mochila promessa natal volto prato portão cadeira ninguém hoje manda longe número geladeira travei ligo respeito ligava respeitava liguei atendeu tempo cara desligou estragado energia escura apagado fim caminho aceso lembrar abraçou piscou apagou sozinha esquentou sentou dormiu liga volta'.split()
