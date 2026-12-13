# Junta las capturas en una sola imagen: por equipo, fila "antes" y fila "despues", en el tiempo.
import sys,os,glob,re
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1];cap=os.path.join(out,"capturas")
try: F=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf",26);f2=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf",20)
except Exception: F=f2=ImageFont.load_default()
W=210
bloques=[]
for dev in sorted(os.listdir(cap)) if os.path.isdir(cap) else []:
    filas=[]
    for tag in ("antes","despues"):
        fs=sorted(glob.glob(os.path.join(cap,dev,tag+"_*.png")))
        ims=[]
        for f in fs:
            m=re.search(r"_(\d\d)_(\d+)\.png$",f);t=("%.2f s"%(int(m.group(2))/100)) if m else "inicio"
            im=Image.open(f).convert("RGB");h=int(im.height*W/im.width);ims.append((im.resize((W,h)),t))
        if ims: filas.append((tag,ims))
    if filas: bloques.append((dev,filas))
if not bloques: print("sin capturas");sys.exit(1)
cols=max(len(r[1]) for b in bloques for r in b[1]);LW=150
alto=0
for dev,filas in bloques: alto+=50+sum(max(i.height for i,_ in ims)+40 for _,ims in filas)+20
img=Image.new("RGB",(LW+cols*(W+10)+10,alto),"white");d=ImageDraw.Draw(img);y=0
for dev,filas in bloques:
    d.text((10,y+10),dev.split("_",1)[1].replace("_"," "),fill="black",font=F);y+=50
    for tag,ims in filas:
        d.text((10,y+60),"ANTES" if tag=="antes" else "AHORA",fill=(200,0,0) if tag=="antes" else (0,140,60),font=F)
        x=LW;hh=0
        for im,t in ims:
            d.text((x+4,y),t,fill="black",font=f2);img.paste(im,(x,y+28));x+=W+10;hh=max(hh,im.height)
        y+=hh+40
    y+=20
img.save(os.path.join(out,"comparacion.png"));print("hoja lista",img.size)
# una hoja por equipo, mas facil de ver
for dev,filas in bloques:
    hh=50+sum(max(i.height for i,_ in ims)+40 for _,ims in filas)
    cc=max(len(ims) for _,ims in filas)
    im2=Image.new("RGB",(LW+cc*(W+10)+10,hh),"white");d2=ImageDraw.Draw(im2);y=0
    d2.text((10,10),dev.split("_",1)[1].replace("_"," "),fill="black",font=F);y=50
    for tag,ims in filas:
        d2.text((10,y+60),"ANTES" if tag=="antes" else "AHORA",fill=(200,0,0) if tag=="antes" else (0,140,60),font=F)
        x=LW;m=0
        for i2,t in ims:
            d2.text((x+4,y),t,fill="black",font=f2);im2.paste(i2,(x,y+28));x+=W+10;m=max(m,i2.height)
        y+=m+40
    im2.save(os.path.join(out,"hoja_"+dev+".png"));print("hoja",dev,im2.size)
