"""Índice da biblioteca 'Nesta Cidade' + formato 'E se...?'. from biblioteca import *"""
from gfx import *
from chibi import chibi, random_cast, SKINS, HAIRS, HAIRC, EXPRS, POSES, HATS, OUTFITS
from lib_sets import SETS as SETS1
from lib_sets2 import SETS2
from lib_sets3 import SETS3
from lib_sets4 import SETS4
import lib_fx3 as fx3
from lib_look import finish, push_in, drift, STYLES
import lib_fx as fx, lib_fx2 as fx2, lib_fx4 as fx4
import lib_motion as mov
import lib_close as close_, lib_game as game
from lib_close import close, eyes_only, two_shot, PRESETS as CLOSE_PRESETS
SETS = dict(SETS1); SETS.update(SETS2); SETS.update(SETS3); SETS.update(SETS4); SETS.update(game.GSETS)
TODS = ['dia', 'tarde', 'noite', 'aurora']
def resumo():
    nc = len(SKINS) * len(HAIRS) * len(HAIRC) * len(EXPRS) * len(POSES)
    return dict(cenarios=len(SETS), cenarios_combinados=len(SETS) * len(TODS) * len(fx.WEATHER),
                personagens_base=nc, personagens_com_chapeu_roupa=nc * len(HATS) * len(OUTFITS),
                expressoes_close=len(EXPRS) + len(CLOSE_PRESETS), avatares_jogo=len(game.AVATARES), telas_celular=len(game.TELAS),
                efeitos_fx2_fx3_fx4=len(fx2.FX2) + len(fx3.FX3) + len(fx4.FX4), looks=len(STYLES))
if __name__ == '__main__': print(resumo())
