#!/usr/bin/env python3
"""THE MORNING LEDGER - Thursday 3 December 2026. Programmatic PIL front page."""
import os, math, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
CREAM=(247,241,227); PAPER=(252,248,238); INK=(23,21,18); MUT=(92,86,76)
RED=(179,58,43); TEAL=(23,107,107); GOLD=(176,124,38); BLUE=(38,74,120)
LINE=(190,180,160); DARK=(28,26,22); WHITE=(255,253,247)

def F(name,size):
    return ImageFont.truetype(os.path.join(ROOT,"fonts",name),size)
SER_B="LiberationSerif-Bold.ttf"; SER="LiberationSerif-Regular.ttf"
SAN_B="LiberationSans-Bold.ttf"; SAN="LiberationSans-Regular.ttf"

img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
M=26; CW=W-2*M

def tw(s,f): return d.textlength(s,font=f)
def fit(s,name,size,maxw):
    while size>8 and tw(s,F(name,size))>maxw: size-=1
    return F(name,size)
def wrap(s,f,maxw):
    words=s.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if tw(t,f)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def para(x,y,s,f,maxw,leading=None,color=INK,maxlines=99):
    leading=leading or int(f.size*1.18)
    for ln in wrap(s,f,maxw)[:maxlines]:
        d.text((x,y),ln,font=f,fill=color); y+=leading
    return y
def tag(x,y,label,src,color):
    f=F(SAN_B,10); s=label; w=tw(s,f)+10
    d.rounded_rectangle([x,y,x+w,y+15],3,fill=color)
    d.text((x+5,y+2),s,font=f,fill=WHITE)
    d.text((x+w+5,y+2),src,font=F(SAN,10),fill=MUT)
    return y+18
def panel(x,y,w,h,fill=PAPER):
    d.rounded_rectangle([x,y,x+w,y+h],6,fill=fill,outline=LINE,width=1)
def head(x,y,s,w,size=21,color=INK):
    f=fit(s,SER_B,size,w)
    # allow wrap to 2 lines at given size if too long
    if tw(s,F(SER_B,size))>w:
        return para(x,y,s,F(SER_B,size),w,int(size*1.05),color,2)
    d.text((x,y),s,font=f,fill=color); return y+int(size*1.08)

# ---------- masthead + DATE (largest element) ----------
d.rectangle([0,0,W,8],fill=INK); d.rectangle([0,8,W,11],fill=RED)
d.text((M,16),"THE  MORNING  LEDGER",font=F(SAN_B,17),fill=INK)
r="PREMIUM GLOBAL EDITORIAL  ·  CUT-OFF 03:00 UTC"
d.text((W-M-tw(r,F(SAN_B,11)),19),r,font=F(SAN_B,11),fill=RED)
date="Thursday 3 December 2026"
df=fit(date,SER_B,72,CW)
d.text(((W-tw(date,df))/2,36),date,font=df,fill=INK)
deck="Ukraine toll rises to at least 25  ·  Riyadh tower hit by debris, Brent $95.53  ·  Kim reportedly heads home  ·  Epstein bill goes to Trump"
deckf=fit(deck,SER_B,16,CW)
d.text(((W-tw(deck,deckf))/2,110),deck,font=deckf,fill=INK); dy=132
# centre deck lines visually by redrawing? keep left, add rules
d.line([M,dy+2,W-M,dy+2],fill=INK,width=2); d.line([M,dy+5,W-M,dy+5],fill=RED,width=1)

# ---------- day in numbers ----------
y=dy+10
nums=[("25","Ukraine deaths\nBBC, provisional"),("4","injured, Riyadh\ntower debris"),
("419–4","House Epstein\nvote, 1 Dec"),("$95.53","Brent crude\n02:05 GMT"),
("3,200 km","Europa Clipper\nflyby tonight"),("704,152","Ford vehicles\nrecalled, 2 Dec")]
d.rounded_rectangle([M,y,W-M,y+50],6,fill=DARK)
d.text((M+10,y+4),"DAY IN NUMBERS",font=F(SAN_B,9),fill=GOLD)
cw=CW/len(nums)
for i,(n,lab) in enumerate(nums):
    x=M+i*cw+10
    if i: d.line([M+i*cw,y+8,M+i*cw,y+42],fill=(90,84,72),width=1)
    d.text((x,y+14),n,font=fit(n,SER_B,23,cw-16),fill=WHITE)
    for j,ln in enumerate(lab.split("\n")):
        d.text((x+tw(n,fit(n,SER_B,23,cw-16))+6 if False else x,y+38+j*0), "",font=F(SAN,9),fill=WHITE)
    # label right of number if fits else below handled by small text under band? place beside
    lx=x+tw(n,fit(n,SER_B,23,cw-16))+5
    for j,ln in enumerate(lab.split("\n")):
        if lx+tw(ln,F(SAN,9))<M+(i+1)*cw-2:
            d.text((lx,y+18+j*11),ln,font=F(SAN,9),fill=(220,214,198))
y+=56

# ---------- UTC timeline ----------
pass  # timeline times are labelled GMT/UTC individually
tl=[("2 Dec ~10:00","Kharkiv bus\nstation, 6 killed"),("2 Dec day","Ukraine attacks;\nSenate Epstein vote"),
("23:00 GMT","Boom over Riyadh\n4 injured"),("23:37 UTC","Kim reportedly\nheads home"),
("00:15 UTC","BBC: Ukraine\ntoll 25"),("02:05 GMT","Brent $95.53\n3rd day of rises"),
("15:00 UTC*","Huang Senate\nhearing *sched."),("20:14 UTC*","Europa Clipper\nflyby *sched.")]
ty=y+22; d.line([M+8,ty,W-M-8,ty],fill=INK,width=2)
for i,(t,lab) in enumerate(tl):
    x=M+14+i*(CW-28)/(len(tl)-1)
    d.ellipse([x-5,ty-5,x+5,ty+5],fill=RED if i<6 else GOLD,outline=WHITE,width=1)
    f=F(SAN_B,9.5 if False else 10)
    d.text((min(max(x-tw(t,f)/2,M),W-M-tw(t,f)),ty-16),t,font=f,fill=INK)
    for j,ln in enumerate(lab.split("\n")):
        d.text((min(max(x-tw(ln,F(SAN,9))/2,M),W-M-tw(ln,F(SAN,9))),ty+8+j*10),ln,font=F(SAN,9),fill=MUT)
y=ty+32

# ---------- lead illustrations (literal, labelled) ----------
def ill_ukraine(x,y,w,h):
    d.rounded_rectangle([x,y,x+w,y+h],5,fill=(226,232,238),outline=LINE)
    # skyline
    for i,bh in enumerate([30,44,26,48,34,40,24]):
        bx=x+10+i*(w-20)/7; bw=(w-20)/7-5
        d.rectangle([bx,y+h-18-bh,bx+bw,y+h-18],fill=(70,82,98) if i%2 else (96,108,124))
        for wy in range(int(y+h-14-bh),int(y+h-24),11):
            for wx in range(int(bx+4),int(bx+bw-5),9):
                d.rectangle([wx,wy,wx+4,wy+5],fill=(245,220,150))
    d.rectangle([x,y+h-18,x+w,y+h],fill=(52,58,66))
    # bus
    bx,by=x+w*0.38,y+h-34
    d.rounded_rectangle([bx,by,bx+74,by+17],4,fill=GOLD)
    for i in range(5): d.rectangle([bx+5+i*14,by+3,bx+15+i*14,by+10],fill=(40,50,64))
    for cx in (bx+13,bx+60): d.ellipse([cx-6,by+12,cx+6,by+24],fill=INK)
    # drones + arcs
    for (dx,dyy) in [(x+34,y+20),(x+w-52,y+16),(x+w*0.55,y+30)]:
        d.line([dx-13,dyy,dx+13,dyy],fill=RED,width=3); d.line([dx,dyy-6,dx,dyy+7],fill=RED,width=3)
        d.ellipse([dx-16,dyy-4,dx-9,dyy+3],outline=RED,width=2); d.ellipse([dx+9,dyy-4,dx+16,dyy+3],outline=RED,width=2)
        d.arc([dx-22,dyy,dx+44,dyy+38],20,120,fill=RED,width=2)
    d.rectangle([x+4,y+3,x+196,y+16],fill=WHITE)
    d.text((x+8,y+5),"KYIV · KHARKIV · ZAPORIZHZHIA · POLTAVA",font=F(SAN_B,9),fill=BLUE)
    d.text((x+8,y+h-15),"Kharkiv bus station: 6 killed",font=F(SAN_B,9),fill=WHITE)

def ill_riyadh(x,y,w,h):
    d.rounded_rectangle([x,y,x+w,y+h],5,fill=(240,226,200),outline=LINE)
    # tower
    tx=x+w*0.36
    d.rectangle([tx,y+16,tx+58,y+h-14],fill=(96,88,76))
    for wy in range(int(y+24),int(y+h-22),12):
        for wx in range(int(tx+6),int(tx+44),11):
            d.rectangle([wx,wy,wx+6,wy+7],fill=(250,236,190))
    # smoke + debris
    for i in range(6):
        r=7+i*2; cx=tx+52+i*9; cy=y+24-i*2
        d.ellipse([cx-r,cy-r//2,cx+r,cy+r//2],fill=(150,146,140))
    for i in range(9):
        px=tx+58+(i*13)%46; py=y+28+(i*11)%20
        d.polygon([(px,py),(px+6,py+3),(px+2,py+8)],fill=RED)
    d.rectangle([x,y+h-14,x+w,y+h],fill=(140,118,84))
    # oil barrel
    bx=x+14; by=y+h-42
    d.rounded_rectangle([bx,by,bx+34,by+32],5,fill=INK)
    d.line([bx,by+12,bx+34,by+12],fill=GOLD,width=3); d.line([bx,by+27,bx+34,by+27],fill=GOLD,width=3)
    d.text((bx+3,by+15),"OIL",font=F(SAN_B,10),fill=WHITE)
    d.rectangle([x+4,y+3,x+118,y+16],fill=WHITE)
    d.text((x+8,y+5),"OLAYA TOWER, RIYADH",font=F(SAN_B,9),fill=RED)
    d.text((x+w-86,y+h-30),"Brent $95.53",font=F(SAN_B,11),fill=INK)

def ill_train(x,y,w,h):
    d.rounded_rectangle([x,y,x+w,y+h],5,fill=(222,236,228),outline=LINE)
    d.polygon([(x,y+h-30),(x+w*0.3,y+22),(x+w*0.55,y+h-30)],fill=(120,150,132))
    d.polygon([(x+w*0.45,y+h-30),(x+w*0.75,y+16),(x+w,y+h-30)],fill=(96,132,112))
    d.rectangle([x,y+h-26,x+w,y+h],fill=(80,74,66))
    for i in range(12): d.line([x+i*w/11,y+h-24,x+i*w/11-8,y+h-4],fill=(190,180,160),width=2)
    # train
    tx,ty2=x+18,y+h-40
    d.rounded_rectangle([tx,ty2,tx+w-70,ty2+22],7,fill=TEAL)
    d.polygon([(tx+w-70,ty2),(tx+w-38,ty2+9),(tx+w-38,ty2+22),(tx+w-70,ty2+22)],fill=(16,84,84))
    for i in range(6): d.rectangle([tx+9+i*30,ty2+5,tx+30+i*30,ty2+15],fill=(245,240,210))
    for cx in range(int(tx+18),int(tx+w-50),34): d.ellipse([cx-6,ty2+20,cx+6,ty2+32],fill=INK)
    d.rectangle([x+4,y+3,x+158,y+16],fill=WHITE)
    d.text((x+8,y+5),"TIANJIN → DANDONG → SINUIJU",font=F(SAN_B,9),fill=TEAL)

def ill_capitol(x,y,w,h):
    d.rounded_rectangle([x,y,x+w,y+h],5,fill=(232,230,240),outline=LINE)
    cx=x+w/2-18
    d.arc([cx-30,y+8,cx+30,y+40],180,360,fill=BLUE,width=5)
    d.line([cx,y+5,cx,y+13],fill=BLUE,width=3); d.ellipse([cx-4,y+2,cx+4,y+10],fill=GOLD)
    d.rectangle([cx-48,y+22,cx+48,y+h-12],fill=(198,208,226),outline=LINE)
    for i in range(7):
        px=cx-38+i*13; d.line([px,y+25,px,y+h-15],fill=(150,152,164),width=4)
    d.rectangle([x+10,y+h-11,x+w-64,y+h-5],fill=BLUE)
    # document
    dx,dy2=x+w-50,y+9
    d.rectangle([dx,dy2,dx+38,dy2+30],fill=WHITE,outline=INK,width=1)
    for i in range(3): d.line([dx+6,dy2+6+i*6,dx+32,dy2+6+i*6],fill=MUT,width=2)
    d.ellipse([dx+22,dy2+18,dx+34,dy2+29],outline=RED,width=2)
    d.rectangle([x+4,y+2,x+172,y+15],fill=WHITE)
    d.text((x+8,y+4),"WASHINGTON · SENATE UNANIMOUS",font=F(SAN_B,9),fill=BLUE)
    d.text((x+w-52,y+h-13),"House 419–4",font=F(SAN_B,10),fill=RED)

def ill_map(x,y,w,h):
    d.rounded_rectangle([x,y,x+w,y+h],5,fill=(214,228,236),outline=LINE)
    # crude continents
    blobs=[[(.02,.34),(.10,.18),(.24,.14),(.31,.26),(.27,.42),(.17,.50),(.07,.46)],
           [( .19,.54),(.29,.54),(.31,.76),(.25,.94),(.19,.74)],
           [( .42,.26),(.52,.16),(.58,.24),(.55,.38),(.45,.38)],
           [( .45,.43),(.58,.41),(.61,.64),(.53,.84),(.46,.64)],
           [( .57,.20),(.82,.12),(.92,.26),(.84,.44),(.68,.48),(.59,.36)],
           [( .78,.66),(.91,.63),(.93,.80),(.80,.83)]]
    for b in blobs:
        d.polygon([(x+px*w,y+py*h) for px,py in b],fill=(150,176,140),outline=(110,140,104))
    pins=[(1,.565,.27),(2,.615,.40),(3,.80,.32),(4,.20,.33),(5,.835,.36),(6,.27,.80),(7,.88,.74)]
    for n,px,py in pins:
        cx,cy=x+px*w,y+py*h
        d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=RED,outline=WHITE,width=1)
        s=str(n); d.text((cx-tw(s,F(SAN_B,10))/2,cy-6),s,font=F(SAN_B,10),fill=WHITE)
    d.text((x+8,y+5),"WHERE IT HAPPENED",font=F(SAN_B,9),fill=BLUE)

# ---------- leads row 1 ----------
lh=148; lw1=612; lw2=CW-lw1-10
panel(M,y,lw1,lh); panel(M+lw1+10,y,lw2,lh)
px=M+12; py=y+9
py=tag(px,py,"CONFIRMED","BBC · Reuters · officials · 2 Dec attacks, toll upd. 00:15 UTC 3 Dec",RED)
py=head(px,py,"At least 25 killed as Russia pounds Ukrainian cities",lw1-24,25)
ill_ukraine(px,py+2,252,60)
tx=px+262
ty2=para(tx,py+2,"Drones/missiles hit Kyiv, Kharkiv, Zaporizhzhia, Poltava Wednesday. BBC toll 25 early today; interior minister 24 killed, 90+ injured — provisional. Kyiv ≥10 dead; Kharkiv bus station 6.",F(SAN,12),lw1-24-262,15)
para(px,py+66,"German embassy + Opera House damaged. Zelensky: deliberate terror. Moscow: energy/logistics struck.",F(SER,12),lw1-24,15,MUT,1)

px2=M+lw1+22; py2=y+9
py2=tag(px2,py2,"CONFIRMED","Reuters · Saudi Civil Defense",RED)
py2=head(px2,py2,"Riyadh tower hit; Brent tops $95",lw2-24,22)
ill_riyadh(px2,py2+2,lw2-24,52)
para(px2,py2+58,"Destroyed Houthi missile debris hit Olaya tower, 23:00 GMT; 4 injured. Iran threatened energy sites.",F(SAN,11),lw2-24,13,INK,3)
y+=lh+8

# ---------- leads row 2: Kim / Epstein / map ----------
lh2=136; cw3=(CW-20)/3
for i in range(3): panel(M+i*(cw3+10),y,cw3,lh2)
px=M+11; py=y+8
py=tag(px,py,"REPORTED","Yonhap / Korea JoongAng Daily",GOLD)
py=head(px,py,"Kim reportedly heads home",cw3-22,20)
ill_train(px,py+1,cw3-22,44)
para(px,py+49,"Train from Tianjin late 2 Dec after tea/lunch with Xi; first state visit in 44 years. Not confirmed.",F(SAN,11),cw3-22,13,INK,3)

px=M+cw3+21; py=y+8
py=tag(px,py,"CONFIRMED","USA Today · CNN · AP",TEAL)
py=head(px,py,"Epstein files bill goes to Trump",cw3-22,20)
ill_capitol(px,py+1,cw3-22,44)
para(px,py+49,"Senate unanimous 2 Dec (House 419–4). Survivors/states could sue over withheld records.",F(SAN,11),cw3-22,13,INK,3)

px=M+2*(cw3+10)+11; py=y+8
d.text((px,py),"NUMBERED PINS",font=F(SAN_B,10),fill=RED); py+=16
ill_map(px,py,cw3-22,66); py+=70
para(px,py,"1 Kyiv  2 Riyadh  3 Tianjin  4 Washington  5 Seoul  6 Montevideo  7 Sydney",F(SAN_B,10),cw3-22,13,INK,3)
y+=lh2+8

# ---------- tier 2 ----------
def icon(x,y,kind,color):
    d.rounded_rectangle([x,y,x+30,y+30],5,fill=color)
    cx,cy=x+15,y+15
    if kind=="scales":
        d.line([cx,y+6,cx,y+24],fill=WHITE,width=2); d.line([x+6,y+9,x+24,y+9],fill=WHITE,width=2)
        d.polygon([(x+3,y+17),(x+11,y+17),(x+7,y+10)],outline=WHITE); d.polygon([(x+19,y+17),(x+27,y+17),(x+23,y+10)],outline=WHITE)
    elif kind=="chip":
        d.rectangle([x+8,y+8,x+22,y+22],outline=WHITE,width=2)
        for i in range(3):
            d.line([x+11+i*5,y+4,x+11+i*5,y+8],fill=WHITE,width=2); d.line([x+11+i*5,y+22,x+11+i*5,y+26],fill=WHITE,width=2)
    elif kind=="craft":
        d.ellipse([cx-6,cy-6,cx+6,cy+6],outline=WHITE,width=2)
        d.line([x+4,y+24,x+26,y+7],fill=WHITE,width=2); d.ellipse([x+22,y+4,x+27,y+9],fill=GOLD)
    elif kind=="chart":
        d.line([x+6,y+24,x+12,y+15,x+17,y+19,x+25,y+7],fill=WHITE,width=3)
    elif kind=="shield":
        d.polygon([(cx,y+4),(x+24,y+8),(x+24,y+17),(cx,y+26),(x+6,y+17),(x+6,y+8)],outline=WHITE,width=2)
    elif kind=="trade":
        d.arc([x+6,y+6,x+24,y+24],300,140,fill=WHITE,width=3); d.arc([x+6,y+6,x+24,y+24],120,320,fill=GOLD,width=3)
    elif kind=="sun":
        d.ellipse([cx-6,cy-6,cx+6,cy+6],fill=(255,210,90))
        for a in range(0,360,45):
            d.line([cx+9*math.cos(math.radians(a)),cy+9*math.sin(math.radians(a)),cx+13*math.cos(math.radians(a)),cy+13*math.sin(math.radians(a))],fill=WHITE,width=2)
    elif kind=="columns":
        for i in range(4): d.line([x+7+i*6,y+10,x+7+i*6,y+23],fill=WHITE,width=3)
        d.polygon([(x+4,y+10),(cx,y+4),(x+26,y+10)],fill=WHITE)
    elif kind=="gavel":
        d.line([x+8,y+24,x+20,y+12],fill=WHITE,width=3); d.rectangle([x+15,y+5,x+26,y+12],fill=WHITE)
    else: # stars
        for (sx,sy) in [(9,9),(20,7),(15,16),(8,22),(23,20)]:
            d.ellipse([x+sx-2,y+sy-2,x+sx+2,y+sy+2],fill=WHITE)
        d.arc([x+4,y+8,x+26,y+24],0,180,fill=GOLD,width=2)

tier=[
("scales",RED,"CONFIRMED","Reuters 02:22 UTC","Seoul: ex-first lady's 5 years upheld","Supreme Court upholds Kim Keon Hee term; 9 years total with sentence already serving. 3 Dec."),
("chip",BLUE,"FORECAST","Fox Business · Reuters","Today 15:00 UTC: Huang faces Senate","Nvidia chief sole witness on AI chip export controls. Scheduled, not yet held."),
("craft",TEAL,"FORECAST","NASA","Tonight 20:14 UTC: Europa Clipper flyby","Swings ~3,200 km from Earth, west of Africa, toward Jupiter. Not yet happened."),
("chart",TEAL,"CONFIRMED","Reuters","Asian shares edge up; dollar strong","MSCI Asia ex-Japan +0.2%, Nikkei +0.5%; 91.3% odds of 25bp Fed hike priced in."),
("shield",RED,"CONFIRMED","Reuters · AP · 2 Dec","Rubio: Ukraine war could 'metastasise'","Poland urges NATO to consider missile shootdowns; Rutte: no consensus."),
("trade",GOLD,"FORECAST","Chatham House · Eurostat","EU–Mercosur council meets today","First trade council in Montevideo; deal applied since 1 May, trade >€100bn/yr."),
("sun",RED,"FORECAST","Bureau of Meteorology","E. Australia severe–extreme heatwave","Sydney ~35°C today, ~37°C Fri; 40°C western suburbs Fri. Fire bans in places."),
("columns",BLUE,"REPORTED","Reuters · 2 Dec","Eisenkot coalition maths narrows","Bloc 48/120 vs Netanyahu camp 46; needs UTJ + Ra'am for 63. Deadline 6 Dec."),
("gavel",INK,"CONFIRMED","AP · Reuters · 2 Dec","US Supreme Court split on AR-15 bans","Arguments heard, no ruling; could affect bans in ~11–12 states + DC."),
("stars",BLUE,"OFFICIAL","ESA · Reuters · 2 Dec","Gaia maps nearly 2bn stars","1.5 trillion observations, 23 dormant black holes; final release ~2030."),
]
d.line([M,y,W-M,y],fill=INK,width=2)
d.text((M,y+4),"ALSO TODAY & OVERNIGHT",font=F(SAN_B,13),fill=INK)
d.text((W-M-tw("pictogram · tag · named source on every story",F(SAN,10)),y+6),"pictogram · tag · named source on every story",font=F(SAN,10),fill=MUT)
y+=24
colw=(CW-14)/2; rowh=37
for i,(kind,color,tg,src,ttl,body) in enumerate(tier):
    cx=M+(i%2)*(colw+14); cy=y+(i//2)*rowh
    icon(cx,cy+2,kind,color)
    tx=cx+37
    # title + tag inline right
    d.text((tx,cy),ttl,font=fit(ttl,SAN_B,12.5 if False else 13,colw-120),fill=INK)
    tgf=F(SAN_B,8); twd=tw(tg,tgf)+8
    d.rounded_rectangle([cx+colw-twd,cy,cx+colw,cy+13],3,fill=color)
    d.text((cx+colw-twd+4,cy+2),tg,font=tgf,fill=WHITE)
    para(tx,cy+15,body+"  ["+src+"]",F(SAN,11),colw-37,11,MUT,2)
y+=5*rowh+4

# ---------- briefs ----------
briefs=[
("3 Dec","Japan services PMI 50.9, 6-month low","Reuters"),
("3 Dec","China services PMI 51.4; jobs fall","Reuters"),
("Vote 5 Dec","Gambia marble election ends campaign","AP"),
("2 Dec","Paraguay ex-first lady charged, $350k alleged","reported"),
("2 Dec","Cape Town: 122 bodies in funeral probe","police"),
("2 Dec","New Jersey shootings: 4 dead incl. officer","AP"),
("2 Dec","Mexico lawmakers camp in institute","Reuters"),
("2 Dec","Kenya launches oil, 20,000 bpd target","official"),
("1–2 Dec","France poverty 5.6m people, 8.8%","AP"),
("2 Dec","Ford recalls 704,152 vehicles, CO risk","Reuters"),
("1–2 Dec","SoCal/Tijuana deluge: at least 3 dead","AP"),
("2 Dec","Trump: $1.5tn defence ask 'cannot be cut'","reported"),
("2 Dec","Spotify: Bad Bunny No.1, 19.5bn streams","Spotify"),
("2 Dec","Chile frees 14 French runners, ~$50k","AP"),
("1–2 Dec","John Wayne airport name row deepens","USA Today"),
("2 Dec","Harry & Meghan denied extra protection","BBC/Reuters"),
("2 Dec eve","Premier League: late winners, Arsenal top","confirmed"),
("1–2 Dec","EU boards shadow-fleet tanker Soufia 1","official"),
("1–2 Dec","Ugandan star Jose Chameleone dies at 47","Reuters"),
("2 Dec","Kharkiv sets day of mourning for 3 Dec","reported"),
("2 Dec","Pope condemns West Bank church attacks*","CNN/AP"),
("2 Dec","Hormuz tanker MT Glasgow hit, crew safe","UKMTO"),
("Ahead","Mercosur leaders summit tomorrow","forecast"),
("Ahead","US payrolls Friday; Fed decision 9 Dec","Reuters"),
]
d.line([M,y,W-M,y],fill=INK,width=2)
d.text((M,y+4),"BRIEFS — DATE-LABELLED",font=F(SAN_B,13),fill=INK)
d.text((W-M-tw("*attacks 1 Dec, Pope spoke 2 Dec",F(SAN,10)),y+6),"*attacks 1 Dec, Pope spoke 2 Dec",font=F(SAN,10),fill=MUT)
y+=24
bcols=4; bw=(CW-(bcols-1)*12)/bcols; browh=27
for i,(dt,ttl,src) in enumerate(briefs):
    cx=M+(i%bcols)*(bw+12); cy=y+(i//bcols)*browh
    if i%bcols: d.line([cx-6,cy+2,cx-6,cy+browh-4],fill=LINE,width=1)
    d.text((cx,cy),dt.upper(),font=F(SAN_B,8.5 if False else 9),fill=RED)
    d.text((cx+tw(dt.upper(),F(SAN_B,9))+5,cy),src,font=F(SAN,9),fill=MUT)
    d.text((cx,cy+11),ttl,font=fit(ttl,SAN_B,11,bw),fill=INK)
y+=6*browh+2

# ---------- footer: date check + how sure ----------
d.rounded_rectangle([M,y,W-M,H-14],6,fill=DARK)
fy=y+7
d.text((M+12,fy),"DATE CHECK — NOT TODAY'S NEWS:",font=F(SAN_B,11),fill=(255,190,120))
fy=para(M+12,fy+15,"Mauritania boat (1 Dec; '224 dead' unconfirmed) · UN Lebanon report (1 Dec) · China space-weapon test (late Oct) · India–NZ draw (1 Dec) · Buffett died 1 Dec, 96 · India delimitation (1 Dec) · Canada cyberattack (30 Nov–1 Dec) · 1 Dec Riyadh missiles ≠ today.",F(SAN,10),CW-24,12,WHITE,2)
d.text((M+12,fy+1),"HOW SURE:  CONFIRMED two sources/record  ·  OFFICIAL named authority  ·  REPORTED attributed/single-source  ·  FORECAST scheduled, not yet happened  ·  UNVERIFIED never printed as fact",font=fit("HOW SURE:  CONFIRMED two sources/record  ·  OFFICIAL named authority  ·  REPORTED attributed/single-source  ·  FORECAST scheduled, not yet happened  ·  UNVERIFIED never printed as fact",SAN_B,10,CW-24),fill=(255,220,160))

img.save(os.path.join(ROOT,"entry.png"),optimize=True)
print("saved",img.size,os.path.getsize(os.path.join(ROOT,"entry.png")))
