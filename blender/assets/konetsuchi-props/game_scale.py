"""Reusable small-screen finish defaults, for new assets only; v02 finishes stay reproducible."""
from palette import surface

# Relative to v02's typical .15 bump and .48/.34/.63 roughness:
# .05 bump = one third; the roughness below is approximately 60% of the prior values.
RULES = {
    "produce": ("produce", dict(rough=.29,coat=.50,coat_rough=.17,sss=.030)),
    "glossy_skin": ("waxed_skin", dict(rough=.22,coat=.55,coat_rough=.14,sss=.025)),
    "foliage": ("produce", dict(rough=.32,coat=.42,coat_rough=.22,sss=.027)),
    "wood": ("wood", dict(rough=.22,coat=.52,coat_rough=.13)),
    "enamel": ("enamel", dict(rough=.18,coat=.57,coat_rough=.12)),
    "cloth": ("cloth", dict(rough=.39,sheen=.48)),
    "paper": ("paper", dict(rough=.44,coat=.04)),
}
DETAIL_EXAGGERATION=1.75
METERS_PER_REFERENCE_CELL=.26
TARGET_PX_PER_CELL=45

def game_surface(key,lo,hi=None,kind="produce",*,direction=(1,1,1)):
    finish,style=RULES[kind]
    return surface("game."+key,lo,hi,finish=finish,bump=.05,depth=.00050,
                   noise=48. if kind!="cloth" else 120.,axis=direction,**style)
