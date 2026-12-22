#!/usr/bin/env python3
"""Render entry.png: Miso the cat works the 3:47 a.m. convenience-store shift.
Local authoring tool only (Pillow); the shipped main.py is stdlib-only.
"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1600, 1200
random.seed(47)
img = Image.new("RGB", (W, H), (18, 38, 52))
d = ImageDraw.Draw(img, "RGBA")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(sz, bold=True): return ImageFont.truetype(FB if bold else FR, sz)
def rr(box, rad, **kw): d.rounded_rectangle(box, rad, **kw)
def txt(x, y, s, sz, fill, anchor="mm", bold=True, stroke=0, sfill=(0,0,0)):
    d.text((x, y), s, font=f(sz, bold), fill=fill, anchor=anchor,
           stroke_width=stroke, stroke_fill=sfill)
def ell(box, **kw): d.ellipse(box, **kw)
def line(pts, fill, w=4): d.line(pts, fill=fill, width=w, joint="curve")

# ---------- room ----------
for y in range(0, 900):  # wall gradient
    t = y / 900
    d.line([(0, y), (W, y)], fill=(int(24+18*t), int(62+26*t), int(78+22*t)))
d.rectangle([0, 880, W, H], fill=(52, 58, 74))            # floor
for i in range(-8, 18):                                   # floor tiles, perspective
    line([(i*160, 880), (i*160-260, H)], (38, 44, 60), 5)
for y, wdt in [(905,3),(945,4),(1000,5),(1075,6),(1170,7)]:
    line([(0,y),(W,y)], (38,44,60), wdt)
ell([250, 1010, 1350, 1180], fill=(255, 210, 120, 26))    # warm pool of light
# ceiling strip + hanging lamps
d.rectangle([0, 0, W, 86], fill=(13, 30, 44))
for x in (300, 800, 1300):
    line([(x, 0), (x, 66)], (10,20,30), 8)
    d.polygon([(x-95,120),(x+95,120),(x+42,62),(x-42,62)], fill=(255,196,84))
    ell([x-95,108,x+95,132], fill=(255,226,150))
    glow = Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.polygon([(x-95,125),(x+95,125),(x+330,760),(x-330,760)], fill=(255,214,130,26))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(30))).convert("RGB"),(0,0))
    d = ImageDraw.Draw(img, "RGBA")

# ---------- window (left): night street ----------
rr([48,150,430,640],18, fill=(10,22,48), outline=(120,200,210), width=8)
ell([300,185,385,270], fill=(245,238,200)); ell([272,178,345,252], fill=(10,22,48))  # crescent
for _ in range(70):
    x,y = random.randint(65,415), random.randint(168,430); r=random.choice([2,2,3])
    ell([x-r,y-r,x+r,y+r], fill=(255,255,230,220))
for bx,bh in [(70,180),(150,250),(245,150),(330,215)]:    # skyline
    d.rectangle([bx,640-bh,bx+78,640], fill=(16,34,66))
    for _ in range(14):
        x,y=random.randint(bx+8,bx+62),random.randint(650-bh,612)
        d.rectangle([x,y,x+9,y+12], fill=(255,205,110))
line([(239,150),(239,640)],(120,200,210),7); line([(48,395),(430,395)],(120,200,210),6)
# neon OPEN sign with glow
for rad,alpha in [(46,40),(30,60)]:
    rr([86,452,392,548],rad, outline=(255,90,160,alpha), width=22)
rr([92,458,386,542],40, outline=(255,120,185), width=7)
txt(239,490,"OPEN",52,(255,190,220),stroke=2,sfill=(180,30,110))
txt(239,528,"24 HOURS",24,(150,240,255),stroke=1,sfill=(20,90,130))

# ---------- back shelves (right) ----------
def shelf(x0,y0,x1,rows,labels):
    rr([x0,y0,x1,y0+rows*118+16],12, fill=(34,72,84), outline=(140,210,205), width=5)
    cols=[(232,84,84),(245,166,66),(84,180,120),(84,140,230),(190,110,220),(240,210,90),(90,200,200)]
    for r in range(rows):
        sy=y0+16+r*118
        for i in range(9):
            px=x0+18+i*((x1-x0-36)//9); pw=(x1-x0-36)//9-10; c=cols[(i+r*3)%len(cols)]
            rr([px,sy,px+pw,sy+82],7, fill=c, outline=(20,40,50), width=2)
            d.rectangle([px,sy+30,px+pw,sy+52], fill=(255,248,230))
        for i in range(0,9,3):
            px=x0+18+i*((x1-x0-36)//9); pw=(x1-x0-36)//9-10
            txt(px+pw/2,sy+41,labels[(i//3+r)%len(labels)],11,(40,50,70))
        d.rectangle([x0+8,sy+86,x1-8,sy+98], fill=(210,170,90))
shelf(1055,150,1560,3,["TUNA","RAMEN","MILK","EGGS","SOUP","TEA","RICE","JAM","OATS"])
txt(1307,132,"SNACKS  •  DRINKS  •  REGRETS",24,(190,240,235))
# fridge glow strip under shelves
rr([1055,538,1560,658],12, fill=(170,230,245), outline=(240,255,255), width=5)
for i in range(10):
    x=1080+i*48; c=[(240,90,90),(90,200,120),(90,150,240),(250,190,70)][i%4]
    rr([x,582,x+30,646],9, fill=c); d.rectangle([x+9,570,x+21,586], fill=(240,240,240))
txt(1235,556,"COLD DRINKS",20,(25,90,110))

# ---------- signs & clock (centre wall) ----------
rr([470,150,1020,238],14, fill=(255,214,92), outline=(120,70,20), width=5)
txt(745,182,"PAWS & GO",46,(90,45,15))
txt(745,218,"convenience store  •  est. 3 a.m.",22,(120,75,30),bold=False)
# clock 3:47
ell([452,252,562,362], fill=(250,248,238), outline=(30,50,70), width=8)
for a in range(12):
    x1,y1=507+42*math.sin(a*math.pi/6),307+ -42*math.cos(a*math.pi/6)
    x2,y2=507+48*math.sin(a*math.pi/6),307-48*math.cos(a*math.pi/6)
    line([(x1,y1),(x2,y2)],(60,70,90),4)
line([(507,307),(507+27*math.sin(3.78*math.pi/6),307-27*math.cos(3.78*math.pi/6))],(30,40,60),9)
line([(507,307),(507+40*math.sin(47*math.pi/30),307-40*math.cos(47*math.pi/30))],(200,60,60),6)
ell([499,299,515,315], fill=(30,40,60))
txt(507,386,"3:47 AM",26,(255,225,160))
# employee of the month
rr([48,662,192,842],10, fill=(250,244,220), outline=(150,110,60), width=4)
txt(120,688,"EMPLOYEE",18,(120,80,40)); txt(120,712,"OF THE MONTH",15,(120,80,40))
ell([82,730,158,798], fill=(245,150,70)); d.polygon([(90,745),(100,718),(118,738)],fill=(245,150,70))
d.polygon([(128,738),(148,718),(154,745)],fill=(245,150,70))
ell([104,758,116,770],fill=(40,30,25)); ell([128,758,140,770],fill=(40,30,25))
line([(114,784),(130,784)],(120,60,40),3); txt(120,820,"MISO ★",19,(120,80,40))
# house rules poster
rr([612,246,868,366],10, fill=(238,250,248), outline=(90,160,155), width=4)
txt(740,268,"HOUSE RULES",24,(35,95,95))
for i,s in enumerate(["1. No mice after midnight","2. Tuna is not currency","3. The bell is not a toy","4. Awake. Barely."]):
    txt(632,296+i*19,s,18,(55,75,85),anchor="lm",bold=False)

# ---------- CAT (hero, centre) ----------
cx, cy = 745, 702
# tail curling round the counter side
for t in range(0,101,4):  # tail tip curling up beside the register
    a=t/100*math.pi*1.1; x=1478+34*math.sin(a); y=905-150*t/100
    ell([x-24,y-24,x+24,y+24], fill=(238,138,58) if (t//14)%2 else (250,170,85))
# body in uniform vest
ell([cx-215,cy+40,cx+215,cy+430], fill=(245,150,70))
d.polygon([(cx-215,cy+430),(cx-150,cy+95),(cx,cy+190),(cx+150,cy+95),(cx+215,cy+430)], fill=(28,110,120))
d.polygon([(cx-150,cy+95),(cx,cy+190),(cx-40,cy+430),(cx-215,cy+430)], fill=(22,92,104))
rr([cx-58,cy+205,cx+58,cy+430],16, fill=(250,244,225))       # shirt front
for yy in (250,305,360): ell([cx-8,cy+yy-8,cx+8,cy+yy+8], fill=(90,70,50))
# (name tag drawn later, over the vest)
# ears
for sgn in (-1,1):
    d.polygon([(cx+sgn*105,cy-205),(cx+sgn*185,cy-330),(cx+sgn*225,cy-150)], fill=(245,150,70), outline=(190,105,45))
    d.polygon([(cx+sgn*135,cy-205),(cx+sgn*180,cy-295),(cx+sgn*200,cy-175)], fill=(250,180,175))
# head
ell([cx-225,cy-248,cx+225,cy+128], fill=(250,162,78), outline=(196,110,48), width=5)
ell([cx-150,cy-42,cx+150,cy+128], fill=(255,226,190))          # muzzle/cheeks
for i,dx in enumerate((-70,-24,24,70)):                        # forehead stripes
    line([(cx+dx,cy-248),(cx+dx*0.8,cy-185)],(205,112,45),13)
for sgn in (-1,1):
    for j in range(3): line([(cx+sgn*215,cy-30+j*38),(cx+sgn*160,cy-18+j*36)],(205,112,45),10)
# cap
d.pieslice([cx-188,cy-322,cx+188,cy-122],180,360, fill=(28,110,120))
rr([cx-222,cy-228,cx+222,cy-196],16, fill=(20,88,100))
txt(cx,cy-262,"PAWS & GO",30,(255,232,160))
# sleepy half-lidded eyes + eye bags
for sgn in (-1,1):
    ell([cx+sgn*112-52,cy-118,cx+sgn*112+52,cy-38], fill=(255,252,240))
    ell([cx+sgn*112-24,cy-96,cx+sgn*112+24,cy-44], fill=(45,90,60))
    ell([cx+sgn*112-10,cy-88,cx+sgn*112+10,cy-52], fill=(20,25,20))
    d.pieslice([cx+sgn*112-54,cy-128,cx+sgn*112+54,cy-58],180,360, fill=(250,162,78))  # heavy lid
    line([(cx+sgn*112-54,cy-93),(cx+sgn*112+54,cy-93)],(170,95,45),7)
    d.arc([cx+sgn*112-46,cy-58,cx+sgn*112+46,cy-6],15,165, fill=(215,140,95), width=6) # eye bag
# nose, mouth, whiskers, fang
d.polygon([(cx-26,cy+8),(cx+26,cy+8),(cx,cy+38)], fill=(235,110,130))
d.arc([cx-58,cy+18,cx,cy+72],0,150, fill=(150,80,55), width=6)
d.arc([cx,cy+18,cx+58,cy+72],30,180, fill=(150,80,55), width=6)
d.polygon([(cx+34,cy+52),(cx+50,cy+52),(cx+42,cy+80)], fill=(255,255,255), outline=(200,180,160))
for sgn in (-1,1):
    for j,dy in enumerate((-8,16,40)):
        line([(cx+sgn*95,cy+22+dy*0.5),(cx+sgn*265,cy+dy)],(255,250,238),5)
# zzz
for i,(zx,zy,zs) in enumerate([(985,402,38),(1018,358,50)]):
    txt(zx,zy,"z",zs,(180,225,255),stroke=2,sfill=(40,90,130))

# ---------- counter ----------
d.polygon([(120,900),(1480,900),(1560,1200),(40,1200)], fill=(96,62,48))
d.polygon([(120,900),(1480,900),(1505,960),(95,960)], fill=(150,102,70))
line([(95,960),(1505,960)],(210,160,105),6)
for x in range(200,1450,180): line([(x,985),(x-25,1180)],(78,50,38),5)
# arms/paws on counter (over counter top)
for sgn,px in ((-1,cx-300),(1,cx+300)):
    line([(cx+sgn*175,cy+165),(px,905)],(245,150,70),84)
    ell([px-72,862,px+72,940], fill=(255,226,190), outline=(205,140,80), width=4)
    for dx in (-38,0,38): line([(px+dx,878),(px+dx,912)],(205,140,80),5)
rr([cx+72,cy+138,cx+199,cy+184],9, fill=(255,255,255), outline=(90,90,90), width=3)  # name tag
txt(cx+135,cy+161,"MISO",27,(35,95,105))
# coffee cup in left paw
rr([cx-392,752,cx-304,872],12, fill=(250,248,240), outline=(160,140,120), width=4)
d.rectangle([cx-392,788,cx-304,832], fill=(200,90,70)); txt(cx-348,810,"COFFEE",16,(255,255,255))
rr([cx-399,734,cx-297,758],9, fill=(120,90,70))
for i in range(3):
    pts=[(cx-370+i*24+10*math.sin(t/9+i),726-t) for t in range(0,58,8)]
    line(pts,(255,255,255,170),6)
# register (right of cat)
rr([1135,700,1410,905],16, fill=(52,64,84), outline=(150,180,200), width=5)
rr([1165,640,1380,735],12, fill=(30,42,60), outline=(150,180,200), width=5)
txt(1272,678,"$ 4.20",40,(130,255,180)); txt(1272,714,"tuna × 1",20,(170,220,255),bold=False)
for r in range(3):
    for c in range(5):
        rr([1162+c*48,755+r*44,1200+c*48,788+r*44],7, fill=(220,228,238) if (r+c)%4 else (255,196,84))
# receipt curling out
pts=[(1408+18*math.sin(t/20),640-t) for t in range(0,104,10)]
for i in range(len(pts)-1):
    line([pts[i],pts[i+1]],(252,250,240),34)
rr([1402,540,1502,576],10, fill=(255,255,255)); txt(1452,558,"thanks!",20,(70,80,100))
# scanner beam to a tuna can
rr([1010,838,1095,905],10, fill=(90,170,220), outline=(40,90,130), width=4)
txt(1052,872,"TUNA",20,(255,255,255))
d.polygon([(1095,858),(1210,800),(1210,900)], fill=(255,60,60,70))
line([(1095,858),(1210,850)],(255,80,80),5)
# tip jar + bell + promo sign on counter
rr([208,760,338,905],16, fill=(200,235,245,150), outline=(230,250,255), width=5)
ell([243,855,323,895], fill=(250,205,90)); ell([258,828,330,866], fill=(240,190,70))
txt(273,792,"TIPS",28,(35,95,105)); txt(273,822,"= tuna",21,(35,95,105))
d.pieslice([452,842,548,916],180,360, fill=(250,210,90), outline=(170,130,40), width=4)
ell([489,828,511,850], fill=(170,130,40)); d.rectangle([446,878,554,892], fill=(120,90,40))
rr([1175,965,1545,1125],12, fill=(255,244,205), outline=(190,140,70), width=5)
txt(1360,1005,"BUY 1 GET 1 FREE*",28,(180,60,50))
txt(1360,1047,"*not the tuna.",24,(90,70,50),bold=False)
txt(1360,1087,"Miso has spoken.",22,(90,70,50),bold=False)

# ---------- mouse customer (front-left, on counter edge) ----------
mx,my=560,1015
line([(mx-70,my+55),(mx-215,my+95),(mx-300,my+55)],(240,170,180),10)   # tail
ell([mx-85,my-30,mx+85,my+95], fill=(168,176,196), outline=(110,120,145), width=4)
ell([mx-38,my-118,mx+58,my-12], fill=(180,188,208), outline=(110,120,145), width=4)
for ex in (mx-30,mx+42):
    ell([ex-30,my-152,ex+30,my-92], fill=(168,176,196)); ell([ex-17,my-139,ex+17,my-105], fill=(250,195,205))
ell([mx+38,my-78,mx+56,my-60], fill=(30,32,42))                          # eye up at cat
ell([mx+58,my-48,mx+76,my-32], fill=(240,140,155))                       # nose
for dy in (-6,8): line([(mx+58,my-40+dy),(mx+118,my-52+dy*2)],(255,255,255),3)
# tiny basket with cheese
for i in range(5): line([(mx+95+i*24,my+38),(mx+105+i*22,my+105)],(210,60,70),7)
line([(mx+88,my+38),(mx+215,my+38)],(210,60,70),9); line([(mx+100,my+105),(mx+205,my+105)],(210,60,70),9)
d.polygon([(mx+112,my+38),(mx+178,my+2),(mx+196,my+38)], fill=(255,205,70), outline=(200,150,40))
for hx,hy in [(mx+140,my+26),(mx+165,my+20)]: ell([hx-8,hy-6,hx+8,hy+6], fill=(225,170,55))
rr([118,1002,452,1062],24, fill=(255,255,255)); d.polygon([(440,1018),(505,1000),(448,1048)], fill=(255,255,255)); txt(285,1032,"just the cheese, thanks",24,(50,60,80))
# cat speech bubble
rr([60,252,442,348],26, fill=(255,255,255))
d.polygon([(408,322),(528,392),(378,348)], fill=(255,255,255))
txt(251,286,"Welcome in.",30,(50,60,80))
txt(251,324,"Please don't be a morning person.",17,(90,100,120),bold=False)

# vignette
vig = Image.new("L",(W,H),0); vd=ImageDraw.Draw(vig)
vd.ellipse([-350,-260,W+350,H+260], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(180))
img = Image.composite(img, Image.new("RGB",(W,H),(8,16,28)), vig)
img.save("entry.png")
print("saved entry.png", img.size)
