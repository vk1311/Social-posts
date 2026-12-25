from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/home/claude/social-posts/february-2027/';O='/home/claude/feb/out/';F='/home/claude/fonts/'
def font(n,size,w,extra=None):
    f=ImageFont.truetype(F+n+'.ttf',size)
    if n=='Archivo': f.set_variation_by_axes([w,extra or 100])
    elif n.startswith('News'): f.set_variation_by_axes([w,extra or 36])
    else: f.set_variation_by_axes([w])
    return f
def rr(im,box,r,fill=None,outline=None,width=0,k=4):
    x0,y0,x1,y1=box;w,h=int(x1-x0),int(y1-y0)
    m=Image.new('L',(w*k,h*k),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*k-1,h*k-1),r*k,fill=255);m=m.resize((w,h),Image.LANCZOS)
    if outline:
        im.paste(Image.new('RGB',(w,h),outline),(int(x0),int(y0)),m)
        if fill is not None: rr(im,(x0+width,y0+width,x1-width,y1-width),r-width,fill)
    else: im.paste(Image.new('RGB',(w,h),fill),(int(x0),int(y0)),m)
def shadow(im,box,r,off=12,blur=24,a=50):
    s=Image.new('L',im.size,0);ImageDraw.Draw(s).rounded_rectangle((box[0],box[1]+off,box[2],box[3]+off),r,fill=a)
    s=s.filter(ImageFilter.GaussianBlur(blur));im.paste(Image.new('RGB',im.size,(0,0,0)),(0,0),s)
def text(im,xy,t,f,fill,anchor='ls',track=0):
    d=ImageDraw.Draw(im)
    if not track: d.text(xy,t,font=f,fill=fill,anchor=anchor);return
    x=xy[0]
    for i,c in enumerate(t):
        d.text((x,xy[1]),c,font=f,fill=fill,anchor=anchor)
        x+=f.getlength(t[i:i+2])-f.getlength(t[i+1:i+2])+track if i+1<len(t) else 0
def wrap(t,f,w):
    out=[];l=''
    for x in t.split():
        if f.getlength((l+' '+x).strip())<=w:l=(l+' '+x).strip()
        else: out.append(l);l=x
    return out+[l]
