# motor3d — Nesta Cidade em 3D de bloquinhos (desde 25/12/2026)
Substitui o desenho 2D (`biblioteca/`, `formato_ese/`), que o Pietro reprovou. **Todo vídeo novo usa este motor.** Exemplos completos: `episodios/3d-2512-12/ep.js` e `episodios/3d-2512-18/ep.js`.

## Passo a passo
```
cd motor3d && npm i && pip install --break-system-packages edge-tts scipy
# 1. roteiro em roteiros/CODIGO.md (formato dos que já existem) e pasta episodios/3d-CODIGO/ com pausas.json (segundos depois da fala; padrão .16)
# 2. VOZ do Pietro (um áudio por personagem): python3 ../formato_ese/separa_vozes.py CODIGO PIPO=a.mp3 PAI=b.mp3 ; python3 prepara.py CODIGO ../episodios/3d-CODIGO 1.15
#    sem voz dele: python3 voz_gratis.py CODIGO ; python3 prepara.py CODIGO ../episodios/3d-CODIGO 1.0
# 2b. PADRÃO desde 26/12, voz de UM narrador (um áudio só): python3 prepara_natural.py CODIGO ../episodios/3d-CODIGO ../vozes/CODIGO/narracao.mp3
#     mantém velocidade e pausas (acelerar e cortar pausa deixou a voz robótica). pausas.json só SOMA silêncio nos momentos de suspense; ajuste.json corrige fala mal alinhada
#     confira o fim: o áudio pode vir cortado (custo alto, frases rápidas demais no final)
# 3. escreva episodios/3d-CODIGO/ep.js
W3=420 LARG=215 COL=9 node render.cjs --fotos 3d-CODIGO planos /tmp/f.jpg      # 1 foto por plano: OLHE e corrija até ficar bom
W3=420 COL=8 node render.cjs --fotos 3d-CODIGO 1.0,1.1,1.2,1.3 /tmp/s.jpg      # quadros seguidos: confira o movimento
nohup node render.cjs 3d-CODIGO /tmp/cru.mp4 > /tmp/r.log 2>&1 &               # ~1,6 s por quadro: 90 s de vídeo = ~75 min
python3 som.py ../episodios/3d-CODIGO sem ; python3 trilha.py ../episodios/3d-CODIGO ../trilhas/misterio-numbers.m4a .3   # trilha (estéreo, só 0:00–0:47 em loop, sem a voz da música, 1/3 da narração) só em mistério/suspense/terror leve (pedido do Pietro em 31/12)
   # SEM MÚSICA desde 31/12 (pedido do Pietro); emocao|aventura|terror|sonho só se ele pedir música de volta
 python3 monta.py ../episodios/3d-CODIGO /tmp/cru.mp4   # tem que imprimir OK (agora também reprova quadro corrompido)
python3 confere.py ARQUIVO_FINAL.mp4   # OK obrigatório antes de commitar e antes de postar (31/12: vídeo travado foi ao ar)
```
Se o render cair, refaça só o trecho: `node render.cjs EP parte.mp4 T0 T1` e junte com concat.

## ep.js
Exporta `GANCHO` (caixa amarela; desde 26/12 deixe `''`, o Pietro não quer texto na tela além da legenda), `CHAVES` (palavras amarelas da legenda), `LACO=1` (fecha o loop), `planos()` e `SONS` ([linha,'palavra',atraso,'efeito',volume], uma lista só, terminando em `]];`).
Plano: `p(linha, 0 | 'palavra' | ['palavra',n], ({D,em})=>{ const s=cena('dia'); ...; return{s,f:(t,c,fala)=>{ ... }} }, {varre:1})`. `t` = segundos do plano, `D` = duração, `em(linha,'palavra')` = quando ela é dita, `c.faz(t,k,A,B,{abre,foco})` = câmera de A para B (p posição, a alvo, f lente, r giro), `c.bate(t)` = tremor, `varre` = borrão rápido no corte.
- `nucleo.js`: física (`mola, queda, salto, joga, treme`), materiais (`mat('#fff',{t:'tijolo|cor|cor'})`), climas (`dia manha tarde noite breu chuva sepia dentro dentronoite`), câmera, acabamento.
- `bonecos.js`: `boneco(s, ELENCO.pipo)`, `figurante(semente)` (cada número é uma pessoa diferente), `poe(t,{x,y,z,ry,pose:[[0,'andar'],[1,'susto']],cara:[[0,'feliz']],olha,fala,up,sq})`. Adulto tem ~4,8 de altura; Pipo ~4. Olhe `POSES` e `EXPR`.
- `cenarios.js`: rua, parque, quarto, cozinha, mercado, escola, cidade, móveis, carro, objetos, efeitos (folhas, chuva, neve, confete, poeira, coracoes, faiscas, vapor).
- `mundos.js`: castelo, arena, floresta (mágica), masmorra, praia, nevada, espaço, sala de aula, golem, dragão, espada, baú, portal, `placar` (número na cabeça), `barraVida`, `placaGigante`, `multidao`.
- `criaturas.js`: solVivo, luaViva, chapeu, caneca, felino (pedra, leoa, filhote), chave, portaGigante, gruta, morroSol, olho; desde 29/12: maoJogo (pedra, papel e tesoura), tvAntiga, pudim, comprido (vulto alto que anda e fareja). Lugar novo de 29/12: sala do espelhão com porta da frente, janela de chuva e a sala do lado de lá (`sala()` em episodios/3d-2912-12/ep.js).
- `panorama.js` (26/12, OBRIGATÓRIO em cena externa): `vale(s,{noite,mirante})` = cidade inteira com centenas de casas, avenida, rio, carros, encostas e 3 filas de montanhas, vista de cima ou de um morrão (`s.topo`, `s.alt(x,z)`); `encosta(s)` = avenida, morro de casinhas e montanhas atrás da praça; `casinhas`, `arvoredo`, `montanhas`, `muitos` (malha repetida barata), `nuvensAltas`. Use com `cena(clima,{nuvens:false,extra:{nd:[90,520]}})` e `L.praca(s,{morros:0})`. Teste: `teste_panorama.js`.
- `festa.js` (27/12): baloes (cacho de mil balões, nó na origem), barracaBaloes, coreto (banda, notas; dir -1 = ao contrário), trave + bolaFutebol, piscina (tanque com frente de vidro), ventilador do circo, gato, sacoPimenta, travesseiro, meia, lenco, bolo, narizVermelho(boneco), onda (bolha do espirro que volta o tempo) e rebobina (HUD do tempo voltando). Teste: `node render.cjs --teste teste_festa.js baloes:1,coreto:1,coisas:1 /tmp/t.jpg`.
- `sombras.js` (30/12, "A corrida das sombras"): `sombraViva(s,o)` = sombra de um boneco que se solta, levanta, corre de perfil, senta e deita (`poe(t,{deita,perfil,estica,larg,olhos})`), `semSombra(q)` tira a sombra de verdade do dono, `faixaSombra` = sombra esticada de braços pra cima que acompanha o terreno até o sol, `sombraPoste`, `torreRelogio` (lugar: torre de 23 de altura com escada em caracol de 112 degraus, `degrau(i)`, `topo`), `patinete`, `bicicleta`, `carrinhoSorvete`, `olhosPoste`. Teste: `teste_sombras.js`. A subida do morro sem casas na frente: `rampa()` em episodios/3d-3012-18/ep.js.
- `chuva.js` (30/12, "A chuva pra cima"): gotasSobe (chuva ao contrário), poca, igreja (sobe inteira) + sino, cachorro, galinha, chinelo, xicara (com vapor), bandeja (40 xícaras), corda (estica e arrebenta; refeita por quadro), rolo, dentadura, varalPao, pomba; lugar: cidadeNuvem (cidade das coisas que caíram pra cima, com ilhas de nuvem). Teste: `node render.cjs --teste teste_chuva.js igreja:1,bichos:1,nuvem:1,pao:1 /tmp/t.jpg`. som.py ganhou os efeitos `sinao` e `alarme`.
- `gota.js` (31/12, "A chuva pra cima" parte 2): gotaGigante (poe(k): 0 chão, .33 barriga, .66 bico, 1 gota; `centro(k)`), fio (fiozinho de chiclete que treme), carta, sacoCartas, cartasVoando, estouro (respingo gigante), cheiroCafe, bikeCao (cachorro de bicicleta); lugar: marLonge (mar com espuma, navio e praia visto da beira da nuvem). Teste: `teste_gota.js`.
- `anovelho.js` (31/12, "O saco do ano velho"): barbaLonga (encolhe), sacoDias (pesado, cochicha, murcha, luz), diaFolha (o dia com rostinho: num, cara, quente, clima chuva), fogos (no telhado; poe(t,u) sobe e estoura), trator (empina), bikeRodinha + fralda (bebê ano novo), mangueira, cicatriz (brilha), posto; lugar: estradaSaida (estrada à noite com postes, placa e montanhas). Teste: `teste_anovelho.js`, `teste_fogos.js`.
- `canal.js` (01/01, "O canal que ninguém sabe quem é" e "Todo mundo grava Nesta cidade"): celular com tela viva (`tela(txt,{rec,aovivo,num,play,cena})`, `luz`), tripe (celular no tripé com luz de REC), celularMao (o boneco grava), telinhas (um celular aceso em cada pessoa do povinho com bracos:2), cadeiraBalanco, lanterna (com facho), sapo + chuvaSapos, guardaChuva, boloAndares, estatuaCoberta, ponteCai (desaba em pedaços, com rio e margens), paoGigante, samambaia, ventiladorTeto, palco (cortina, luzes e microfone), oculosEscuros (serve na vaca: `oculosEscuros(vaca,{y:2.75,z:2.3,w:1.35})`), paoFoguete (explode em fatias); lugar: relogioDentro (a sala atrás do mostrador gigante da torre, com engrenagens, pêndulo, olhos e boca de engrenagem que fala). Lugar da sala do vô com ventilador: `salaVo()` em episodios/3d-0101-18/ep.js. Teste: `teste_canal1.js`. Na câmera, `f` é o ângulo de visão (maior = mais aberto).
- `catalogo.js`: fotos de tudo. **A cada episódio, some à biblioteca pelo menos 1 cenário e 2 objetos ou criaturas novos** e registre aqui.

## Qualidade (o que o Pietro cobra)
- **Escala e profundidade (pedido dele em 26/12, sobre o morro do seu Amaro: "parecia só um morrinho... tem que ter a cidade lá embaixo, no fundo, com profundidade"):** cada cenário tem que ter o tamanho que a história conta. Se sobe um morrão, mostre a subida e a cidade pequena lá embaixo. Se voa, câmera do alto com a cidade no chão. Nunca uma parede reta de fundo.
- **O que a fala diz tem que aparecer** (a meia, a bola no gol, o lenço). Rosto de quem se abraça visível. Confira COMEÇO, MEIO e FIM de cada plano (15%, 62%, 93% do tempo) em fotos de pelo menos 280 px: em 26/12 isso pegou câmera atravessando o teto e bola que não entrava.
- **De vez em quando, roteiro no estilo "gigante":** ver `roteiros/ESTILO-GIGANTE.md`.
- Tudo se mexe com peso: chega com `mola`, cai com `queda`, pula com `salto`; ninguém nasce parado na pose. Câmera sempre andando (dolly, giro, por baixo, por cima), com foco no personagem e fundo desfocado.
- Plano de 0,8 a 3 s. Cada fala vira uma AÇÃO vista, não um boneco falando. Closes em no máximo 1/3.
- Luz conta a história: noite sempre com uma luz quente perto do rosto; nada de rosto escuro.
- Rosto acima da legenda (y 1440). Confira nas fotos: rosto cortado, objeto na frente do rosto, placa cortada.
- Personagens e lugares NOSSOS: nunca copiar boneco, roupa, logo ou nome de jogo, anime, marca ou pessoa real. O Pipo tem topete em "?", moletom laranja com estrela e tênis amarelo.
- **Desde 26/12 (pedido do Pietro):** só a história. Sem pedir nada, sem cartões de escolha, sem texto ou efeito que a cena não peça. Um narrador só. 12h = história em 2 partes (uma por dia), 18h = história fantasiosa única, 2min a 2min50 cada, NUNCA 3 min ou mais. Modelos: roteiros/2612-12, 2712-12 e 2612-18.
- **Fundo é parte da história.** `lugares.js` tem praça antiga, prefeitura, poço, estação, cofre, parede de fechaduras, padaria, ladeira, ponte, morro do sol, vila, serra. Todo plano tem 3 camadas (perto, meio, longe) e algo se mexendo. Céu vazio não passa: use `serra`, prédios, montanhas ou nuvens.
- **Peça especial:** todo vídeo ganha criatura, item e lugar feitos só para ele.
- **Abraço:** sempre `abracados(t,alto,baixo,{x,z})` (bonecos.js). Pose 'abraco' com os dois de frente parece beijo.
- **Terror:** climas `terror` (noite), `sinistro` (dia estranho), `cova` (subterrâneo), `terrordentro` (dentro de casa) e trilha `terror`. Luz perto do rosto (menos de 4 unidades) com intensidade até 15, senão estoura.
- `povinho(s,{n,pos,ry,pula,bracos,vela})` = multidão leve, até centenas. Não ponha gente entre a câmera e o herói.
