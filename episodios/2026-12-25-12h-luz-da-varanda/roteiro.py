import re, os
TITLE='A LUZ DA VARANDA'; WORD=''; HOOK='Oito anos com a mesma luz acesa… por causa de uma promessa.'
_R={'PIPO':'pipo','VÓ':'vo','HOMEM':'homem'}; _L={5,17,21,23,24,25,27,28,29}
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','roteiros','2512-12.md')
LINES=[(_R[b],c.strip(),0.3)+(('lento',) if int(a) in _L else ()) for a,b,c in re.findall(r'^(\d+)\. \*\*(.+?):\*\* (.+)$',open(_p).read(),re.M)]
if os.environ.get('DEMO'): LINES=LINES[:5]
VOICES={'pipo':('pt-BR-AntonioNeural','+5%','+0Hz'),'vo':('pt-BR-FranciscaNeural','-8%','-12Hz'),'homem':('pt-BR-AntonioNeural','-6%','-22Hz')}
KEYWORDS='luz varanda apaga último filho casa acesa oito anos chuva ninho passarinho apagar dormir falta'.split()
