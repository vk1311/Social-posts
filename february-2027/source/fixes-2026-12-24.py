# Redraws one post and five ads on top of the first versions (commit a0afb23). Set S, O and F in lib.py. Fonts are the open ones in snortlo engine/fonts.
from lib import *
import math
# ---- kg-0203
im=Image.open(S+'kg-0203_1.png').convert('RGB');k=4
Y=(232,181,22)
w=im.crop((727,836,792,894));w=w.resize((int(65*.85),int(58*.85)),Image.LANCZOS)
im.paste(w,(122,380))
ov=Image.new('L',(60*k,120*k),0);d=ImageDraw.Draw(ov)
pts=[(24,8),(25,40),(24,88)]
d.line([(x*k,y*k) for x,y in pts],fill=255,width=10*k,joint='curve')
for a,b in [((24,90),(11,72)),((24,90),(38,71))]: d.line([(a[0]*k,a[1]*k),(b[0]*k,b[1]*k)],fill=255,width=9*k)
for x,y in [(24,8),(24,90),(11,72),(38,71)]: d.ellipse(((x-4.6)*k,(y-4.6)*k,(x+4.6)*k,(y+4.6)*k),fill=255)
ov=ov.resize((60,120),Image.LANCZOS)
im.paste(Image.new('RGB',(60,120),Y),(122,436),ov)
im.save(O+'kg-0203_1.png')
# ---- kg-ad1
N=(21,48,74);G=(32,77,58);BG=(243,245,242)
def kgscreen(w,h,secs,pad):
    s=Image.new('RGB',(w,h),BG);d=ImageDraw.Draw(s)
    d.rectangle((0,0,w,92),fill=(244,196,48));text(s,(w/2,60),'Demo: a made-up cottage',font('Archivo',26,650),N,'ms')
    y=92+58;H=font('Archivo',36,700,125);B=font('Archivo',30,430)
    for i,(t,b) in enumerate(secs):
        if i: d.line((pad,y-44,w-pad,y-44),fill=(214,220,214),width=2);y+=12
        text(s,(pad,y),t,H,G);y+=50
        for l in wrap(b,B,w-2*pad): text(s,(pad,y),l,B,N);y+=41
        y+=44
    print('kg screen end',y,h);return s
secs=[('Check-in','From 4 pm. The lockbox is on the left of the porch door, under the birdhouse.'),('Parking','Two cars fit on the gravel pad beside the cottage.'),('Local picks','Bakery: go early, the buns are gone by 10.')]
def paste_r(im,s,x,y,r):
    m=Image.new('L',(s.width*4,s.height*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,s.width*4-1,s.height*4-1),r*4,fill=255);im.paste(s,(x,y),m.resize(s.size,Image.LANCZOS))
im=Image.open(S+'ads/kg-ad1-front-desk_4x5.png').convert('RGB')
s=kgscreen(442,980,secs,24);paste_r(im,s,540,487,58);im=im.crop((0,0,1080,1350));im.save(O+'kg-ad1-front-desk_4x5.png')
im=Image.open(S+'ads/kg-ad1-front-desk_9x16.png').convert('RGB')
s=kgscreen(492,672,secs[:1]+[('Parking','Two cars fit on the gravel pad.'),secs[2]],26);paste_r(im,s,490,711,58);im.save(O+'kg-ad1-front-desk_9x16.png')
# ---- nb common
D=(28,30,28);GR=(32,109,26);MU=(74,82,76)
def logo(im_src,box,size):
    return Image.open(S+im_src).convert('RGB').crop(box).resize((size,size),Image.LANCZOS)
M=lambda s,w:font('Manrope',s,w)
def nb1(n,dy,by):
    im=Image.open(S+'ads/'+n).convert('RGB');d=ImageDraw.Draw(im)
    d.rectangle((228,440+dy,700,482+dy),fill=(255,255,255))
    text(im,(234,473+dy),'Wednesday, 1:00 PM',M(36,500),D)
    text(im,(963,472+dy),'Sample',M(28,500),(96,102,97),'rs')
    b=(84,by,996,by+84);shadow(im,b,24,8,18,60);rr(im,b,24,(255,255,255))
    L=Image.open(S+'ads/nb-ad2-then-now_4x5.png').convert('RGB').crop((84,1230,140,1286));paste_r(im,L.resize((56,56)),102,by+14,13)
    text(im,(174,by+54),'NeatBookings',M(34,750),D,track=-.6)
    text(im,(970,by+53),'Free for one person. neatbookings.com',M(28,600),D,'rs')
    im.save(O+n)
nb1('nb-ad1-notification_4x5.png',0,1242)
nb1('nb-ad1-notification_9x16.png',225,1490)
def nb2(n,y0,y1):
    im=Image.open(S+'ads/'+n).convert('RGB');d=ImageDraw.Draw(im)
    rr(im,(529,y0-3,996,y1+3),30,(255,255,255),GR,3)
    H=y1-y0;pad=34
    text(im,(562,y0+72),'Services',M(42,750),D)
    top=y0+104;ch=(H-104-74-20)//2
    for i,(t,m) in enumerate([('Cut and style','45 minutes'),('Colour consult','30 minutes')]):
        b=(558,top+i*(ch+20),967,top+i*(ch+20)+ch)
        rr(im,b,18,(255,255,255),(208,214,208),2)
        yy=b[1]+(ch-190)//2
        text(im,(582,yy+34),t,M(36,750),D);text(im,(582,yy+82),m,M(30,500),MU)
        rr(im,(582,yy+110,943,yy+110+72),14,GR);text(im,(762,yy+157),'Book',M(32,700),(255,255,255),'ms')
    text(im,(762,y1-26),'Sample page',M(26,500),MU,'ms')
    im.save(O+n)
nb2('nb-ad2-then-now_4x5.png',469,1123);nb2('nb-ad2-then-now_9x16.png',677,1391)
def nb3(n,py,b0,b1,st,wipe):
    im=Image.open(S+'ads/'+n).convert('RGB');d=ImageDraw.Draw(im)
    d.rectangle((0,wipe,1080,b1+14),fill=(255,255,255))
    x=84;f=M(31,700)
    for t in ['Cut hair?','Fix bikes?','Teach piano?','Walk dogs?']:
        w=int(f.getlength(t))+50;rr(im,(x,py,x+w,py+72),36,(255,255,255),GR,3);text(im,(x+w/2,py+47),t,f,GR,'ms');x+=w+14
    print('pills',x)
    rr(im,(84,b0,996,b1),30,(239,245,239))
    text(im,(120,b0+76),'How booking works',M(48,750),D,track=-.8);text(im,(120,b0+126),'About a minute. No account needed.',M(32,500),MU)
    y=b0+126+st*0+66
    for i,(t,s) in enumerate([('Choose a service',['See the length and price up front.']),('Pick a time',['Only open times are shown, in your time zone.']),('Confirm',['You get an email with a link to change or','cancel, and a reminder before your visit.'])]):
        rr(im,(118,y,184,y+66),33,(255,255,255),GR,2);text(im,(151,y+45),str(i+1),M(33,750),GR,'ms')
        text(im,(212,y+30),t,M(38,750),D)
        for j,l in enumerate(s): text(im,(212,y+76+j*42),l,M(31,500),MU)
        y+=st
    print('last',y-st+76+42,b1)
    im.save(O+n)
nb3('nb-ad3-beginners_4x5.png',377,483,1100,128,366);nb3('nb-ad3-beginners_9x16.png',622,722,1396,146,604)
# ---- wp-ad1
def wp1(n,y0,y1):
    im=Image.open(S+'ads/'+n).convert('RGB');K=(19,36,46);P=(190,24,93)
    b=(396,y0,996,y1);shadow(im,b,30,10,24,70);rr(im,b,30,(255,255,255));d=ImageDraw.Draw(im)
    cx,cy=960,y0+36
    for s in (1,-1): d.line((cx-10,cy-10*s,cx+10,cy+10*s),fill=(84,96,104),width=3)
    text(im,(430,y0+66),'FREE GUIDE',M(25,800),P,track=2.5)
    f=M(37,600);x=430
    for t,c in [("What’s eating your ",K),('evenings',P),('?',K)]: text(im,(x,y0+126),t,f,c);x+=f.getlength(t)
    print('wp head',x)
    text(im,(430,y0+176),'Pick one. I’ll email the one-page guide.',M(27,500),(70,84,92))
    top=y0+206;gh=(y1-28-top-14)//2;w=259;g=M(29,700)
    for i,t in enumerate(['Chasing payments','Quotes going quiet','Phone tag','Still on paper']):
        xx=430+(i%2)*(w+14);yy=top+(i//2)*(gh+14);rr(im,(xx,yy,xx+w,yy+gh),22,(255,255,255),(200,205,205),2)
        
        L=wrap(t,g,w-24)
        for j,l in enumerate(L): text(im,(xx+w/2,yy+gh/2+10+(j-(len(L)-1)/2)*33),l,g,K,'ms')
    im.save(O+n)
wp1('wp-ad1-tap-one_4x5.png',762,1180);wp1('wp-ad1-tap-one_9x16.png',956,1420)
