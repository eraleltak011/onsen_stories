"""Make the numbered product sheet after Blender renders both preview scenes."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys
P=Path(__file__).resolve().parent
font_path=sys.argv[1] if len(sys.argv)>1 else '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
names=['夜更けの月','田園鉄道','喫茶時間','雪山の朝','紫のグルーヴ',
       '7インチ盤','杉のスタンド','レコードケース','卓上ラジオ','カセット',
       '喫茶カップ','コーヒー缶','雑誌三冊','ローテーブル','ジュークボックス',
       'LP試聴棚','喫茶ラジオ卓']
im=Image.open(P/'listening-sheet.png').convert('RGB')
d=ImageDraw.Draw(im)
font=lambda size:ImageFont.truetype(font_path,size,index=0)
d.text((78,72),'こね土の小物庫  /  レコードと喫茶',font=font(45),fill='#393230')
d.text((80,128),'BLENDER ASSETS   /   17 COLLECTIONS',font=font(22),fill='#5d5047')
for i,name in enumerate(names):
    x=200+(i%5)*271;y=397+(i//5)*247
    d.rounded_rectangle((x-105,y-30,x+105,y+7),12,fill='#eee7dd')
    d.text((x,y-12),f'{i+1:02d}  {name}',font=font(18),fill='#40372f',anchor='mm')
im.save(P/'listening-catalog.jpg',quality=89,optimize=True)
Image.open(P/'listening-at-45px.png').convert('RGB').save(P/'listening-at-45px.jpg',quality=94,optimize=True)
