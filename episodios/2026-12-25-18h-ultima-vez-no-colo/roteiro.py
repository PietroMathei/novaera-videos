import re, os
TITLE='A ÚLTIMA VEZ NO COLO'; WORD=''; HOOK='O número no braço do meu pai só diminuía.'
_R={'PIPO':'pipo','VÓ':'vo','HOMEM':'homem','PAI':'pai'}; _L={8, 10, 11, 15, 19, 20, 21, 22, 23, 25, 26}      # falas de emoção: pausa maior depois
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','roteiros','2512-18.md')
LINES=[(_R[b],c.strip(),{25: 0.9, 26: 0.8, 28: 0.7, 20: 0.7, 22: 0.8, 23: 0.8}.get(int(a),0.6 if int(a) in _L else 0.42)) for a,b,c in re.findall(r'^(\d+)\. \*\*(.+?):\*\* (.+)$',open(_p).read(),re.M)]
VOICES={'pipo':('pt-BR-AntonioNeural','+5%','+0Hz'),'vo':('pt-BR-FranciscaNeural','-8%','-12Hz'),'homem':('pt-BR-AntonioNeural','-6%','-22Hz'),'pai':('pt-BR-AntonioNeural','-6%','-22Hz')}
KEYWORDS='pai número braço colo nasci seis mil chorava dormia pedia mercado chuva portão caía cresci vergonha chão desculpa manga rápido espiei um zero manda carregou parou tropecei mão cansei campeão guardando última uso guardo usava guardava carro fingi parado pesado devagar passos vinte dois cozinha força levantar dedinho nasceu vez dá aceita acaba troca'.split()
