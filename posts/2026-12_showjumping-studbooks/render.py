import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/claude/instagram-and-tiktok-mygroom-automation'
INC=R+'/photos/incoming/unsplash/'; LIB=R+'/photos/library/'
OUT=R+'/posts/2026-12_showjumping-studbooks/'
W,H=1080,1350
FB=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',s)
FX=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',s)
FM=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',s)
ICON=Image.open(R+'/tools/brand/icon.jpg').convert('RGB').resize((64,64))
def crop(p,fy=0.4,fx=0.5):
    im=Image.open(p).convert('RGB'); k=max(W/im.width,H/im.height)
    im=im.resize((int(im.width*k)+1,int(im.height*k)+1),Image.LANCZOS)
    x=int((im.width-W)*fx); y=int((im.height-H)*fy); return im.crop((x,y,x+W,y+H))
def shadow_text(img,xy,txt,f,fill=(255,255,255),anchor='mm',blur=8):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(sh)
    d.text(xy,txt,font=f,fill=(0,0,0,220),anchor=anchor); sh=sh.filter(ImageFilter.GaussianBlur(blur))
    img.paste(sh,(0,0),sh); ImageDraw.Draw(img).text(xy,txt,font=f,fill=fill,anchor=anchor)
def band(img,y0,y1,a=150):
    ov=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for y in range(y0,y1):
        t=min(1,(y-y0)/60, (y1-y)/60); d.line([(0,y),(W,y)],fill=(0,0,0,int(a*max(0,t))))
    img.alpha_composite(ov)
def brand(img,n,tot):
    ov=Image.new('RGBA',img.size,(0,0,0,0)); dd=ImageDraw.Draw(ov)
    for y in range(0,170): dd.line([(0,y),(W,y)],fill=(0,0,0,int(150*(1-y/170))))
    img.alpha_composite(ov)
    img.paste(ICON,(48,44)); d=ImageDraw.Draw(img)
    d.text((126,60),'MyGroom',font=FB(30),fill=(255,255,255))
    d.text((W-48,76),f'{n}/{tot}',font=FM(26),fill=(230,230,230),anchor='rm')
def frame(photo,fy=0.4,fx=0.5):
    # black frame like the original: photo inset on black
    bg=Image.new('RGBA',(W,H),(0,0,0,255)); ph=crop(photo,fy,fx).resize((W-80,H-80)).convert('RGBA')
    bg.paste(ph,(40,40)); return bg
slides=[]
tot=12
def cover():
    im=frame(INC+'sj-warmblood-black-7Xp9wDCxivc.jpg',0.25)
    band(im,700,1180,170)
    shadow_text(im,(W//2,800),'Top 10 showjumping',FX(76))
    shadow_text(im,(W//2,890),'studbooks of 2026',FX(76))
    shadow_text(im,(W//2,985),'The official WBFSH world ranking',FM(38),(235,235,235))
    shadow_text(im,(W//2,1255),'Photos are for illustration only',FM(24),(200,200,200),blur=4)
    brand(im,1,tot); return im
data=[(10,'Westphalian','5,415',INC+'sj-jump-kWazDy-kUVE.jpg',0.35),
(9,'SBS (Belgium)','5,514',INC+'sj-jump-G2-A6RW_t0U.jpg',0.45),
(8,'Hanoverian','6,004',INC+'sj-jump-UUK7si52z8s.jpg',0.4),
(7,'Irish Sport Horse','6,943',INC+'sj-jump-dEGSlkYXlaM.jpg',0.35),
(6,'Oldenburg','6,995',INC+'sj-warmblood-sun-Olt577JtPM0.jpg',0.3),
(5,'KWPN (Dutch)','7,095',INC+'sj-jump-ishekMw_16s.jpg',0.35),
(4,'BWP (Belgian Warmblood)','7,591',INC+'sj-jump-pZfOOILWcmU.jpg',0.35),
(3,'Holsteiner','8,020',INC+'sj-jump-vdHWDgUTcIk.jpg',0.3),
(2,'Zangersheide','8,059',LIB+'horse-field/5210b744-ab2a-4202-b837-721acfeb454e.jpg',0.4),
]
def point(n,name,pts,ph,fy,idx):
    im=frame(ph,fy); band(im,1000,1270,170)
    f=FX(64) if len(name)<18 else FX(52)
    shadow_text(im,(W//2,1090),f'{n}. {name}',f)
    shadow_text(im,(W//2,1170),f'{pts} WBFSH points',FM(36),(235,235,235))
    brand(im,idx,tot); return im
def first():
    im=frame(INC+'sj-jump-9bOYXUlfyik.jpg',0.3,0.35)
    band(im,980,1280,175)
    shadow_text(im,(W//2,1060),'1. Selle Français',FX(68))
    shadow_text(im,(W//2,1142),'8,610 WBFSH points',FM(36),(235,235,235))
    shadow_text(im,(W//2,1202),'Number one for the 4th year running',FM(30),(242,154,115))
    brand(im,11,tot); return im
def end():
    im=Image.new('RGBA',(W,H),(0,0,0,255)); d=ImageDraw.Draw(im)
    shadow_text(im,(W//2,420),'Surprised by any?',FX(64))
    shadow_text(im,(W//2,540),'Which studbook',FX(70),(242,154,115))
    shadow_text(im,(W//2,625),'is your horse?',FX(70),(242,154,115))
    shadow_text(im,(W//2,730),'Tell us in the comments',FM(36),(235,235,235))
    for i,l in enumerate(['Ranking: WBFSH world ranking list, jumping studbooks,','30/09/2026 (FEI results 1 Oct 2025 to 30 Sep 2026).','Photos are for illustration and don\'t show the studbooks named.']):
        d.text((W//2,1000+i*38),l,font=FM(24),fill=(170,170,170),anchor='mm')
    d.rounded_rectangle([W//2-230,1120,W//2+230,1200],radius=40,fill=(242,154,115))
    d.text((W//2,1160),'Free app: link in bio',font=FB(34),fill=(255,255,255),anchor='mm')
    brand(im,12,tot); return im
out=[cover()]+[point(*x,i+2) for i,x in enumerate(data)]+[first(),end()]
os.makedirs(OUT,exist_ok=True)
for i,im in enumerate(out,1):
    im.convert('RGB').save(OUT+f'{i:02d}.jpg',quality=90); im.convert('RGB').save(OUT+f'{i:02d}.png')
ims=[im.convert('RGB').resize((270,338)) for im in out]
c=Image.new('RGB',(270*6,338*2),'white')
for i,im in enumerate(ims): c.paste(im,((i%6)*270,(i//6)*338))
c.save(OUT+'preview.jpg',quality=88); print('ok')
