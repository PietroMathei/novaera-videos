"""Índice da biblioteca 'Nesta Cidade'. from biblioteca import *"""
from gfx import *
from chibi import chibi, random_cast, SKINS, HAIRS, HAIRC, EXPRS, POSES, HATS, OUTFITS
from lib_sets import SETS as SETS1
from lib_sets2 import SETS2
from lib_sets3 import SETS3
import lib_fx3 as fx3
from lib_look import finish, push_in, drift, STYLES
import lib_fx as fx, lib_fx2 as fx2
SETS = dict(SETS1); SETS.update(SETS2); SETS.update(SETS3)
TODS = ['dia', 'tarde', 'noite', 'aurora']
def resumo():
    nc = len(SKINS) * len(HAIRS) * len(HAIRC) * len(EXPRS) * len(POSES)
    return dict(cenarios=len(SETS), cenarios_combinados=len(SETS) * len(TODS) * len(fx.WEATHER),
                personagens_base=nc, personagens_com_chapeu_roupa=nc * len(HATS) * len(OUTFITS),
                efeitos_fx2_fx3=len(fx2.FX2) + len(fx3.FX3), looks=len(STYLES))
if __name__ == '__main__': print(resumo())
