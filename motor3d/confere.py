"""Confere se um vídeo está inteiro (nenhum quadro ou som corrompido). Uso: python3 confere.py arquivo.mp4 [...]
Imprime OK ou CORROMPIDO. Rode SEMPRE antes de commitar, depois de qualquer mudança no arquivo (trocar som, remontar) e antes de postar.
Motivo: em 31/12 os dois vídeos refeitos "sem música" saíram com ~7 s travados no começo (quadros quebrados) e o das 12h foi ao ar assim."""
import sys,subprocess as sp
ruim=0
for f in sys.argv[1:]:
    e=sp.run(['ffmpeg','-hide_banner','-v','error','-i',f,'-f','null','-'],capture_output=True,text=True).stderr.strip()
    n=len(e.splitlines()) if e else 0
    print(('OK ' if n==0 else f'CORROMPIDO ({n} erros) ')+f); ruim+=n>0
sys.exit(1 if ruim else 0)
