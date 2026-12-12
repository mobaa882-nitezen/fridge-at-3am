#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. - Secret Life.
When the human sleeps, the fridge becomes a secret world:
party, karaoke, poker, spa, and food romance, all in one frame.
Program writes ONE image to /output/entry.png (1024x1024). Two texts only.
Only dependency: Pillow.
"""
import os, random
from PIL import Image, ImageDraw, ImageFont
W=H=1400; OUT="/output/entry.png"
NAVY=(13,18,43); ICE=(216,242,250); STEEL=(196,209,220); STEEL_D=(126,143,160)
INK=(28,34,52); WHITE=(255,255,255); CREAM=(255,243,214); YELLOW=(255,205,66)
CHEESE=(255,183,49); RED=(235,84,84); GREEN=(88,184,96); GREEN_D=(43,128,66)
PICKLE=(122,199,92); ORANGE=(246,137,51); PINK=(255,158,183); BROWN=(146,90,52)
BLUE=(72,143,225); PURPLE=(139,108,216)
img=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(img,"RGBA")
def font(s):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        try: return ImageFont.truetype(p,s)
        except Exception: pass
    return ImageFont.load_default()
def rr(b,r,**k): d.rounded_rectangle(b,radius=r,**k)
def el(b,**k): d.ellipse(b,**k)
def ln(p,fill=INK,w=10): d.line(p,fill=fill,width=w,joint="curve")
def poly(p,**k): d.polygon(p,**k)
def eyes(cx,cy,gap=30,r=14,look=(0,0),happy=False):
    for s in (-1,1):
        x=cx+s*gap
        if happy: d.arc([x-r,cy-r,x+r,cy+r],200,340,fill=INK,width=7)
        else:
            el([x-r,cy-r,x+r,cy+r],fill=WHITE,outline=INK,width=4)
            el([x+look[0]-6,cy+look[1]-6,x+look[0]+6,cy+look[1]+6],fill=INK)
def smile(cx,cy,r=24,open_m=False):
    if open_m: d.pieslice([cx-r,cy-r,cx+r,cy+r],15,165,fill=(120,45,45),outline=INK,width=4)
    else: d.arc([cx-r,cy-r,cx+r,cy+r],20,160,fill=INK,width=8)
def arm(x1,y1,x2,y2):
    ln([(x1,y1),(x2,y2)],w=13); el([x2-15,y2-15,x2+15,y2+15],fill=WHITE,outline=INK,width=4)
def heart(cx,cy,s=28,c=RED):
    el([cx-s,cy-s//2,cx,cy+s//2],fill=c); el([cx,cy-s//2,cx+s,cy+s//2],fill=c)
    poly([(cx-s+4,cy),(cx+s-4,cy),(cx,cy+s)],fill=c)
# fridge shell + shelves
rr([150,60,1250,1320],70,fill=STEEL,outline=INK,width=10)
rr([225,135,1175,1255],45,fill=ICE,outline=STEEL_D,width=8)
for y in (520,880): rr([225,y,1175,y+28],12,fill=STEEL,outline=STEEL_D,width=5)
ln([(700,548),(700,880)],fill=STEEL_D,w=8); ln([(700,908),(700,1255)],fill=STEEL_D,w=8)
# clock 3:00
el([1035,165,1165,295],fill=WHITE,outline=INK,width=7)
ln([(1100,230),(1100,185)],w=9); ln([(1100,230),(1140,230)],w=9); el([1091,221,1109,239],fill=RED)
# text 1 banner
rr([270,155,980,235],35,fill=PURPLE,outline=INK,width=6)
d.text((625,195),"3 A.M. SECRET LIFE!",font=font(60),fill=WHITE,anchor="mm",stroke_width=2,stroke_fill=INK)
# TOP: party disco, pizza dancing, soda DJ
ln([(420,235),(420,285)],fill=STEEL_D,w=6)
el([355,285,485,415],fill=(190,220,255),outline=INK,width=6)
for yy in (320,350,380): ln([(365,yy),(475,yy)],fill=WHITE,w=3)
for xx in (390,420,450): ln([(xx,292),(xx,408)],fill=WHITE,w=3)
# pizza slice dancing with sunglasses
poly([(560,300),(760,300),(660,500)],fill=CHEESE,outline=INK)
rr([545,275,775,330],25,fill=BROWN,outline=INK,width=6)
for (x,y) in [(620,360),(700,380),(660,430)]:
    el([x-24,y-24,x+24,y+24],fill=RED,outline=INK,width=4)
rr([595,335,650,370],10,fill=INK); rr([670,335,725,370],10,fill=INK); ln([(650,350),(670,350)],fill=INK,w=8)
smile(660,420,26,True); arm(575,390,490,320); arm(745,390,830,320)
# soda DJ with headphones
rr([880,320,1010,520],24,fill=RED,outline=INK,width=7)
rr([880,320,1010,365],18,fill=STEEL,outline=INK,width=5)
d.arc([865,330,1025,470],180,360,fill=INK,width=14)
rr([855,410,895,475],14,fill=INK); rr([995,410,1035,475],14,fill=INK)
eyes(945,440,gap=30,r=14,happy=True); smile(945,475,24,True)
# eggs party guests top-left
for cx in (330,450):
    el([cx-52,400,cx+52,520],fill=WHITE,outline=INK,width=6)
    eyes(cx,450,gap=24,r=12,happy=True); smile(cx,482,20,True)
    arm(cx-48,470,cx-90,410); arm(cx+48,470,cx+90,410)
# MIDDLE LEFT: karaoke burger singer
el([300,640,560,760],fill=ORANGE,outline=INK,width=7)  # bun top
rr([300,730,560,790],20,fill=GREEN,outline=INK,width=5)
rr([300,785,560,850],25,fill=BROWN,outline=INK,width=6)
el([300,835,560,905],fill=ORANGE,outline=INK,width=7)
eyes(430,705,gap=36,r=16,happy=True); smile(430,745,30,True)
arm(545,790,640,720); ln([(640,720),(675,675)],fill=INK,w=12); el([655,635,705,685],fill=STEEL_D,outline=INK,width=5)
for (mx,my) in [(300,600),(620,620),(560,580)]:
    el([mx-15,my-11,mx+15,my+11],fill=PURPLE); ln([(mx+14,my),(mx+14,my-48)],fill=PURPLE,w=7); ln([(mx+14,my-48),(mx+40,my-36)],fill=PURPLE,w=7)
# MIDDLE RIGHT: poker table cheese vs pickle, cheating
el([760,760,1140,900],fill=GREEN_D,outline=INK,width=8)
el([790,780,1110,880],fill=GREEN,outline=WHITE,width=4)
for (x,y) in [(880,820),(950,840),(1020,815)]:
    rr([x,y,x+52,y+72],8,fill=WHITE,outline=INK,width=4)
    heart(x+26,y+30,14,RED)
for (x,y,c) in [(850,875,RED),(920,885,BLUE),(990,875,YELLOW)]:
    el([x-24,y-12,x+24,y+12],fill=c,outline=INK,width=4)
# cheese player holding card behind back
poly([(760,600),(900,600),(830,760)],fill=CHEESE,outline=INK)
eyes(830,665,gap=28,r=13,look=(8,0)); smile(830,700,22)
rr([725,690,775,760],8,fill=WHITE,outline=INK,width=4); heart(750,720,13,RED)
# pickle player sunglasses
el([980,580,1080,770],fill=PICKLE,outline=INK,width=7)
rr([990,640,1025,670],8,fill=INK); rr([1035,640,1070,670],8,fill=INK)
smile(1030,710,22,True)
# BOTTOM LEFT: spa carrot in bath, cucumber eyes, bubbles
rr([285,1080,640,1230],40,fill=WHITE,outline=INK,width=8)
rr([285,1080,640,1140],35,fill=(170,225,255),outline=INK,width=5)
poly([(420,920),(500,920),(460,1120)],fill=ORANGE,outline=INK)
for dx in (-35,0,35): ln([(460,920),(460+dx,855)],fill=GREEN_D,w=12)
el([405,975,450,1020],fill=GREEN,outline=GREEN_D,width=5)
el([470,975,515,1020],fill=GREEN,outline=GREEN_D,width=5)
smile(460,1050,24)
rr([400,905,520,945],18,fill=PINK,outline=INK,width=5)  # towel turban
for (x,y,r) in [(330,1060,22),(590,1050,28),(520,1030,18),(370,1010,16)]:
    el([x-r,y-r,x+r,y+r],fill=(255,255,255,180),outline=BLUE,width=4)
# BOTTOM RIGHT: romance strawberry + chocolate
poly([(800,980),(940,980),(870,1180)],fill=RED,outline=INK)
for dx in (-40,0,40): ln([(870,980),(870+dx,925)],fill=GREEN_D,w=11)
eyes(870,1045,gap=30,r=14,happy=True); smile(870,1085,24,True)
el([805,1070,845,1100],fill=PINK); el([895,1070,935,1100],fill=PINK)
rr([960,960,1120,1180],24,fill=BROWN,outline=INK,width=8)
for yy in (1010,1070,1130): ln([(970,yy),(1110,yy)],fill=(110,65,35),w=6)
eyes(1040,1045,gap=30,r=14,happy=True); smile(1040,1085,24,True)
arm(935,1080,965,1080)
for (x,y,s) in [(870,900,30),(960,870,24),(1040,910,34),(920,820,20)]:
    heart(x,y,s,PINK if s%2 else RED)
# text 2 speech bubble bottom centre
rr([430,1185,970,1265],35,fill=WHITE,outline=INK,width=6)
d.text((700,1225),"SHHH... HUMAN SLEEPING",font=font(46),fill=RED,anchor="mm")
# confetti
random.seed(3)
for _ in range(70):
    x=random.randint(245,1155); y=random.randint(250,1240)
    d.rectangle([x,y,x+13,y+6],fill=random.choice([RED,YELLOW,GREEN,BLUE,PINK,PURPLE,ORANGE]))
rr([150,60,1250,1320],70,outline=INK,width=10)
os.makedirs("/output",exist_ok=True)
img=img.resize((1024,1024)); img.save(OUT,"PNG",optimize=True)
print(f"Wrote {OUT} (1024x1024)")
