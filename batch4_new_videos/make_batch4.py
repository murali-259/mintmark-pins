"""Batch 4 image pins (2:3, 1000x1500). Art = frames from our own videos + our AI eclipse art."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'; SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; SANSR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
W,H=1000,1500; YEL=(255,210,90); NAVY=(22,38,78)
FR, OUT = sys.argv[1], sys.argv[2]
def crop(path,cx=0.5,cy=0.5):
    im=Image.open(path).convert('RGB'); iw,ih=im.size
    cw,ch=(int(ih*2/3),ih) if iw/ih>2/3 else (iw,int(iw*1.5))
    x=min(max(int(cx*iw-cw/2),0),iw-cw); y=min(max(int(cy*ih-ch/2),0),ih-ch)
    return im.crop((x,y,x+cw,y+ch)).resize((W,H),Image.LANCZOS)
def shade(im,top=0.75,bottom=0.8,ht=560,hb=420):
    im=im.convert('RGBA'); ov=Image.new('RGBA',im.size); d=ImageDraw.Draw(ov)
    for y in range(H):
        a=0
        if y<ht: a=top*(1-y/ht)**1.3
        if y>H-hb: a=max(a,bottom*((y-(H-hb))/hb)**1.3)
        if a: d.line([(0,y),(W,y)],fill=(5,8,20,int(255*a)))
    return Image.alpha_composite(im,ov).convert('RGB')
def fit(d,t,p,s,mw):
    while s>20 and d.textlength(t,font=ImageFont.truetype(p,s))>mw: s-=2
    return ImageFont.truetype(p,s)
def hook(im,lines,y=70,size=92,gap=112):
    d=ImageDraw.Draw(im)
    for i,t in enumerate(lines):
        f=fit(d,t,SERIF,size,920); d.text((W/2,y+i*gap),t,font=f,fill='white' if i==0 else YEL,anchor='mt',stroke_width=8,stroke_fill='black')
    return im
def sub(im,lines,y,size=40,fill='white'):
    d=ImageDraw.Draw(im)
    for i,t in enumerate(lines):
        f=fit(d,t,SANS,size,900); d.text((W/2,y+i*(size+16)),t,font=f,fill=fill,anchor='mt',stroke_width=5,stroke_fill='black')
    return im
def button(im,text='WATCH THE FULL VIDEO',y=1388,col=NAVY):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(SANS,36); w=d.textlength(text,font=f)+90
    d.rounded_rectangle([W/2-w/2,y,W/2+w/2,y+72],radius=36,fill=col,outline=YEL,width=3); d.text((W/2,y+36),text,font=f,fill='white',anchor='mm'); return im
def brand(im,text,y=1340):
    ImageDraw.Draw(im).text((W/2,y),text,font=ImageFont.truetype(SANS,28),fill='white',anchor='mm',stroke_width=4,stroke_fill='black'); return im
def pill(im,text,y,size=44):
    d=ImageDraw.Draw(im); f=ImageFont.truetype(SANS,size); w=d.textlength(text,font=f)+70
    d.rounded_rectangle([W/2-w/2,y,W/2+w/2,y+size+40],radius=(size+40)//2,fill=(0,0,0),outline=YEL,width=4)
    d.text((W/2,y+(size+40)/2),text,font=f,fill=YEL,anchor='mm'); return im

# 1) eclipse 100 years (14 Dec)
im=shade(crop(f'{FR}/e_total.png',0.27,0.5),0.8,0.85)
im=hook(im,['LONGEST SOLAR ECLIPSE','IN 100 YEARS'],size=88)
im=pill(im,'6 MIN 23 SEC OF DARKNESS',1180)
im=brand(im,'MINTMARK  |  2027 SKY EVENT'); button(im).save(f'{OUT}/02_eclipse-100years_14122026.jpg',quality=92)
# 2) eclipse India (16 Dec)
im=shade(crop('/mnt/project-files/mintmark/sky_calendar_2027/thumbnails_v2/ai_city_partial_clean.png',0.725,0.5),0.85,0.85,640)
im=hook(im,['2027 SOLAR ECLIPSE','WHAT WILL INDIA SEE?'],size=86)
im=sub(im,['A partial eclipse in the afternoon.','How much depends on where you live.'],1170,38)
im=brand(im,'MINTMARK  |  NIGHT SKY',1320); button(im).save(f'{OUT}/02_eclipse-india_16122026.jpg',quality=92)
# 3) Voyager 1 light-day (27 Dec)
im=shade(crop(f'{FR}/v_dish.png',0.5,0.5),0.85,0.85)
im=hook(im,['VOYAGER 1 IS','1 LIGHT-DAY AWAY'],size=92)
im=sub(im,['A signal from Earth takes','about 24 hours to reach it'],1160,42)
im=brand(im,'MINTMARK  |  SPACE FACTS',1320); button(im).save(f'{OUT}/01_voyager-lightday_27122026.jpg',quality=92)
# 4) Doomsday equation (28 Dec)
src=crop(f'{FR}/d_inf.png',0.82,0.5); col=[src.getpixel((990,y)) for y in range(H)]
im=Image.new('RGB',(W,H)); _d=ImageDraw.Draw(im)
for _y in range(H): _d.line([(0,_y),(W,_y)],fill=col[min(max(_y,420),H-1)] if _y<420 else col[_y])
pts=[(-20,1120),(180,1010),(330,1050),(500,880),(610,930),(760,700),(860,740),(1020,420)]
_d.line(pts,fill=(200,40,45),width=9,joint='curve')
for p in pts[1:-1]: _d.ellipse([p[0]-14,p[1]-14,p[0]+14,p[1]+14],outline=(200,40,45),width=7)
_d.text((90,1000),'\u221e',font=ImageFont.truetype(SANS,230),fill='white',anchor='mm')
im=im.filter(ImageFilter.GaussianBlur(0.6)); im=shade(im,0.6,0.85)
im=hook(im,['THE 1960','DOOMSDAY EQUATION'],size=92)
im=sub(im,['It said people would reach','INFINITY in 2026.'],560,46)
im=sub(im,['Why was the math wrong?'],1190,44,YEL)
im=brand(im,'MINTMARK  |  HISTORY FACTS',1320); button(im,'WATCH THE FULL STORY').save(f'{OUT}/01_doomsday-equation_28122026.jpg',quality=92)
# 5) 4 sky dates (30 Dec)
im=shade(crop(f'{FR}/e_crescent36.png',0.97,0.5),0.8,0.6)
ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov)
rows=[('11 FEB','Jupiter at its best'),('6-7 MAY','Meteors, no Moon'),('2 AUG','Longest eclipse in 100 yrs'),('18 OCT','Saturn at its best')]
y0=330
band=Image.new('RGBA',(W,H)); _bd=ImageDraw.Draw(band); _bd.rectangle([0,0,W,930],fill=(5,8,20,250)); [_bd.line([(0,y),(W,y)],fill=(5,8,20,int(238*(1-(y-930)/140)))) for y in range(930,1070)]; im=Image.alpha_composite(im.convert('RGBA'),band).convert('RGB')
im=hook(im,['4 SKY DATES','TO SAVE IN 2027'],size=96)
for i,(a,b) in enumerate(rows):
    y=y0+i*150; d.rounded_rectangle([70,y,930,y+124],radius=28,fill=(8,14,40,248),outline=(255,210,90,255),width=3)
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im)
for i,(a,b) in enumerate(rows):
    y=y0+i*150+62; d.text((115,y),str(i+1),font=ImageFont.truetype(SERIF,64),fill=YEL,anchor='lm')
    d.text((190,y),a,font=ImageFont.truetype(SANS,44),fill='white',anchor='lm')
    d.text((420,y),b,font=fit(d,b,SANSR,36,490),fill=(225,230,245),anchor='lm')
im=brand(im,'MINTMARK  |  NIGHT SKY 2027',1320); button(im).save(f'{OUT}/01_sky-dates_30122026.jpg',quality=92)
# 6) eclipse safety (1 Jan)
im=shade(crop(f'{FR}/e_disc05.png',0.27,0.5),0.8,0.85)
im=hook(im,['NEVER LOOK AT','THE SUN DIRECTLY'],size=92)
im=sub(im,['Not even during an eclipse.'],290,42,YEL)
im=sub(im,['Use certified eclipse glasses','or a pinhole projection'],1150,42)
im=brand(im,'MINTMARK  |  ECLIPSE SAFETY',1320); button(im).save(f'{OUT}/01_eclipse-safety_01012027.jpg',quality=92)
