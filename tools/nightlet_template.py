"""Nightlet Ad-Template: setzt Headline, Chat-Bubbles und Markenzeile auf ein Bild ohne Text.
Aufruf:  python3 nightlet_template.py spec.json ausgabe.jpg
spec.json: {"image": "...png", "headline": ["ZEILE 1", "ZEILE 2"], "user": "...", "reply": "...", "footer": "Nightlet · ..."}
Benötigt Inter.ttf im selben Ordner (setup.sh lädt sie)."""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1350
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'Inter.ttf')
def font(size,weight):
    f=ImageFont.truetype(FONT,size); f.set_variation_by_name(weight); return f
def tracked(d,xy,text,f,fill,track):
    widths=[d.textlength(c,font=f) for c in text]; total=sum(widths)+track*(len(text)-1)
    x=xy[0]-total/2; y=xy[1]
    for c,w in zip(text,widths):
        d.text((x,y),c,font=f,fill=fill); x+=w+track
def cover(img):
    r=max(W/img.width,H/img.height); img=img.resize((round(img.width*r),round(img.height*r)),Image.LANCZOS)
    l=(img.width-W)//2; t=(img.height-H)//2; return img.crop((l,t,l+W,t+H))
def wrap(d,text,f,maxw):
    words=text.split(); lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def bubble(base,text,right,y,label=None):
    d=ImageDraw.Draw(base); f=font(38,'Regular'); lab=font(24,'Bold')
    lines=wrap(d,text,f,640); lh=50; padx,pady=32,22
    tw=max(d.textlength(l,font=f) for l in lines)
    lw=d.textlength(label,font=lab) if label else 0
    bw=max(tw,lw)+2*padx; bh=len(lines)*lh+2*pady+(36 if label else 0)
    x=W-70-bw if right else 70
    ov=Image.new('RGBA',base.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.rounded_rectangle((x,y,x+bw,y+bh),radius=34,fill=(10,132,255,255) if right else (233,233,235,255))
    base.alpha_composite(ov); d=ImageDraw.Draw(base); ty=y+pady
    if label: d.text((x+padx,ty),label,font=lab,fill=(20,20,20)); ty+=36
    for l in lines:
        d.text((x+padx,ty),l,font=f,fill=(255,255,255) if right else (20,20,20)); ty+=lh
    return y+bh
def render(spec,out):
    img=cover(Image.open(spec['image']).convert('RGB')).convert('RGBA')
    g=Image.new('L',(1,H))
    for yy in range(H):
        a=0
        if yy<420: a=int(150*(1-yy/420))
        if yy>H-520: a=max(a,int(170*((yy-(H-520))/520)))
        g.putpixel((0,yy),a)
    shade=Image.new('RGBA',(W,H),(10,8,12,0)); shade.putalpha(g.resize((W,H))); img.alpha_composite(shade)
    hf=font(52,'Medium')
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh); y=96
    for line in spec['headline']:
        tracked(sd,(W/2,y+3),line,hf,(0,0,0,210),6); y+=70
    sh=sh.filter(ImageFilter.GaussianBlur(9)); img.alpha_composite(sh); img.alpha_composite(sh)
    d=ImageDraw.Draw(img); y=96
    for line in spec['headline']:
        tracked(d,(W/2,y),line,hf,(245,239,230),6); y+=70
    by=H-180-spec.get('bubble_block',300)
    by=bubble(img,spec['user'],True,by)+22
    bubble(img,spec['reply'],False,by,label='Nightlet')
    tracked(d,(W/2,H-82),spec['footer'].upper(),font(22,'Medium'),(240,234,224),5)
    img.convert('RGB').save(out,quality=93)
if __name__=='__main__':
    render(json.load(open(sys.argv[1])),sys.argv[2])
