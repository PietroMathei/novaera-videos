# Vozes gravadas no CapCut (pelo Pietro)
Uma pasta por vídeo com o código do roteiro: vozes/DDMM-HH/ (ex.: vozes/1512-18/), um arquivo por fala: DDMM-HH_NN.mp3.
Pode vir um áudio por personagem: o separa_vozes.py corta em falas (ver o fim de formato_ese/README.md).
Roteiros (inclui 2112-18, 2212-12 e 2212-18): doc "Roteiros para voz no CapCut"
(https://claude.ai/artifact/NEjQge5cEGnxt65AazqZku, project id abfab747-8213-482e-9bf3-b7d480199162).
Se a pasta existir, a tarefa roda `python3 formato_ese/vozes_externas.py vozes/DDMM-HH <pasta_do_episodio>` no lugar do gen_voz.py.
Se não existir, usa o MESMO texto do doc com a voz grátis (Edge TTS).
