"""Additional clay bathhouse dioramas, inspired by the existing background plates.
Usage: blender --background --python-exit-code 1 --python blender/bath_rooms.py
Exports preview GLBs only; gameplay maps and background plates remain authored separately.
"""
import math
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import clay
import props
from export_glb import export_room

B = clay.rbox
C = clay.cyl


def shell(room, wooden=False):
    scene = clay.reset_scene()
    props._M.clear()
    clay.RNG.seed(7)
    M = clay.palette()
    floor = M['wood'] if wooden else M['tile_a']
    B('foundation', -.2, -.2, -.35, 14.2, 11.2, 0, M['stone'])
    for x in range(14):
        for y in range(11):
            B(f'floor_{x}_{y}', x+.025, y+.025, 0, x+.975, y+.975, .08,
              floor if wooden or (x+y)%2 else M['tile_b'], r=.025, seg=2)
    B('back_wall', 0, 10.85, 0, 14, 11.1, 5.5, M['plaster'])
    for x in (0, 13.8):
        B('side_wall', x, 0, 0, x+.2, 11, 5.5, M['wood'] if wooden else M['plaster'])
        for y in (.2, 5.5, 10.7):
            B('pillar', x-.06, y, 0, x+.26, y+.3, 5.8, M['wood_dark'])
        B('side_beam', x-.12, 0, 5.35, x+.32, 11.2, 5.75, M['wood_dark'])
    B('back_beam', -.2, 10.5, 5.35, 14.2, 11.2, 5.8, M['wood_dark'])
    for x0,x1 in ((0,5.2),(8.8,14)):
        clay.front_rail('front', x0, x1, .8, M['plaster'], M['wood'], M['stone'])
    for x in (5.1,8.8):
        B('entry_post', x, -.05, 0, x+.22, .22, 2.8, M['wood'])
    B('entry_lintel', 5, 0, 2.65, 9.1, .22, 2.9, M['wood'])
    clay.noren('entrance', 5.35, 8.7, .1, 2.7, 1, M['moss_cloth'] if wooden else M['indigo'], M['wood'], M['paper'])
    for x in (.45,13.55):
        clay.lantern('lantern', x, 5, 3.4, M['wood_dark'], M['paper'])
    return scene,M


def window(M, shoji=False):
    B('window', 2.2, 10.55, 2.15, 11.8, 10.8, 5.15, M['paper'] if shoji else M['moss'])
    for x in (2.1,5.3,8.5,11.7):
        B('window_frame', x, 10.4, 2.05, x+.13, 10.6, 5.25, M['wood_dark'])
    for z in (2.05,5.15):
        B('window_frame', 2.1, 10.4, z, 11.9, 10.6, z+.14, M['wood_dark'])
    if shoji:
        for x in range(3,12):
            B('shoji_grid', x, 10.38, 2.15, x+.055, 10.45, 5.15, M['wood'])
        for z in (2.8,3.55,4.3):
            B('shoji_grid', 2.2, 10.38, z, 11.8, 10.45, z+.055, M['wood'])
    else:
        rng=random.Random(22)
        for i in range(15):
            x=rng.uniform(2.6,11.2); z=rng.uniform(2.6,4.7)
            clay.blob(f'garden_foliage_{i}', x, 10.38, z, 1.7, .3, .8, M['green'] if i%2 else M['moss'])


def towel(M,x,y,z):
    for k in range(2):
        B('towel',x,y,z+k*.15,x+.75,y+.45,z+.14+k*.15,M['paper'],r=.07)


def bath():
    scene,M=shell('bath')
    window(M)
    def tub(name,x0,y0,x1,y1,mat):
        B(name+'_base',x0,y0,.08,x1,y1,.3,M['stone'],r=.12)
        B(name+'_water',x0+.25,y0+.25,.3,x1-.25,y1-.25,.78,M['water'],r=.15)
        for a,b,c,d in ((x0,y0,x1,y0+.3),(x0,y1-.3,x1,y1),(x0,y0,x0+.3,y1),(x1-.3,y0,x1,y1)):
            B(name+'_rim',a,b,.2,c,d,1.05,mat,r=.12)
        # Subtle pale ripples on the surface.
        for radius in (.25,.5,.8):
            clay.torus(name+'_ripple',(x0+x1)/2,(y0+y1)/2,.79,radius,.012,M['paper'],rot=(0,0,0))
    tub('main_bath',.7,3.1,5.6,9.8,M['celadon'])
    tub('small_bath',9.1,8.1,12.7,10.2,M['moss'])
    B('stone_spout',1.2,9,.95,1.8,9.7,1.8,M['stone'],r=.2)
    for i in range(4):
        y=2.4+i*1.4
        props.bench(f'wash_stool_{i}',12,y,length=.7)
        B('mirror_frame',13.5,y-.42,1.3,13.69,y+.42,2.65,M['wood'])
        B('mirror',13.45,y-.34,1.4,13.5,y+.34,2.55,M['celadon'])
        C('tap',13.25,y,.85,1.15,.09,M['brass'])
        C('soap',13.1,y+.35,.85,1.2,.12,M['white'])
    props.basket('towel_basket',1.4,1.1)
    props.plant('plant',12.7,10.1,size=.8)
    return scene


def changing():
    scene,M=shell('changing',True)
    window(M,True)
    # Open cubbies along the left wall, containing wicker baskets.
    for z in (.12,1,1.9,2.8):
        B('shelf',.3,2,z,1.8,9.9,z+.12,M['wood'])
    for y in (2,4,6,8,9.8):
        B('rack_divider',.35,y,.15,1.75,y+.12,2.9,M['wood_dark'])
    for row in range(3):
        for col in range(4):
            props.basket(f'basket_{row}_{col}',1.05,3+col*1.9,z=.25+row*.9,size=.65)
    props.bench('long_bench',3.1,5.5,rot=math.pi/2,length=5.5)
    B('vanity_top',11.2,3.3,1.25,13.5,8.5,1.45,M['wood'])
    for y in (3.5,8):
        for x in (11.45,13.15):
            B('vanity_leg',x,y,.1,x+.18,y+.18,1.3,M['wood_dark'])
    for y in (4.5,7):
        mirror=clay.blob('oval_mirror',13.5,y,2.7,.13,1.2,1.8,M['celadon'])
        clay.torus('mirror_rim',13.45,y,2.7,.72,.07,M['brass'],rot=(0,math.pi/2,0))
        props.bench('vanity_stool',10.7,y,length=.65)
    towel(M,11.6,7.5,1.46)
    props.plant('vanity_plant',12,8,size=.5,z=1.46)
    B('scale_base',11.7,1,.08,12.8,2,.25,M['white'],r=.12)
    B('scale_stem',12.6,1.7,.2,12.75,1.9,1.7,M['white'])
    C('scale_dial',12.65,1.65,1.45,1.6,.37,M['paper'],rot=(math.pi/2,0,0))
    return scene


def sauna():
    scene,M=shell('sauna',True)
    # Cedar boards on all three walls.
    for x in range(28):
        B('cedar_back',x*.5,10.55,.1,x*.5+.47,10.82,5.3,M['wood'],r=.02,seg=1)
    for x in (.2,13.6):
        for y in range(22):
            B('cedar_side',x,y*.5,.1,x+.18,y*.5+.47,5.3,M['wood'],r=.02,seg=1)
    for i,(y,z) in enumerate(((7.3,.65),(9,1.3))):
        for x in (2.5,6.5,10.5):
            props.bench(f'tier_{i}_{x}',x,y,length=3.9)
            # Raise the complete bench as a group.
            clay.bpy.data.objects[f'tier_{i}_{x}'].location.z=z-.5
        towel(M,2,y-.2,z)
        towel(M,10,y-.2,z)
    props.bench('side_bench',12.4,4.8,rot=math.pi/2,length=3.6)
    B('heater',1.1,2,.1,3,4.2,1.8,M['charcoal'],r=.1)
    rng=random.Random(12)
    for i in range(22):
        clay.blob(f'hot_stone_{i}',rng.uniform(1.25,2.85),rng.uniform(2.2,4),rng.uniform(1.7,2.1),.45,.4,.35,M['stone'])
    for y in (2,4.3):
        B('guard_post',.8,y,.1,1,y+.16,1.5,M['wood'])
        B('guard_rail',.8,y,1.3,3.5,y+.16,1.5,M['wood'])
    for x in (1.25,1.65,2.05,2.45,2.85):
        B('heater_glow',x,1.98,.4,x+.12,2,1.1,M['paper'],r=.04)
    C('clock',12.2,10.25,3.6,3.75,.6,M['paper'],rot=(math.pi/2,0,0))
    B('clock_hand',12.15,10.12,3.6,12.22,10.18,4,M['charcoal'],r=.01)
    return scene


if __name__ == '__main__':
    for name,build in (('bath',bath),('changing',changing),('sauna',sauna)):
        export_room(name,build())
