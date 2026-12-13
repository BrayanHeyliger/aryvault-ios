# Junta las capturas en una sola imagen: una fila por equipo con la guía, el menú arriba y el menú abajo.
import sys,os
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1];cap=os.path.join(out,"capturas")
try: F=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf",30);f2=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf",24)
except Exception: F=f2=ImageFont.load_default()
H=900;cols=[("1_guia.png","Guía (instalación nueva)"),("2_menu_arriba.png","Menú al abrir"),("3_menu_abajo.png","Menú abajo del todo")]
filas=[]
for dev in sorted(os.listdir(cap)) if os.path.isdir(cap) else []:
    ims=[]
    for fn,t in cols:
        p=os.path.join(cap,dev,fn)
        if os.path.exists(p):
            im=Image.open(p).convert("RGB");ims.append((im.resize((int(im.width*H/im.height),H)),t))
    if ims:
        nm=open(os.path.join(cap,dev,"nombre.txt")).read().strip() if os.path.exists(os.path.join(cap,dev,"nombre.txt")) else dev
        filas.append((nm,ims))
if not filas: print("sin capturas");sys.exit(1)
W=max(sum(i.width+30 for i,_ in ims) for _,ims in filas)+30
img=Image.new("RGB",(W,len(filas)*(H+110)+20),"white");d=ImageDraw.Draw(img);y=10
for nm,ims in filas:
    d.text((30,y),nm,fill="black",font=F);x=30
    for im,t in ims:
        d.text((x,y+44),t,fill=(60,60,60),font=f2);img.paste(im,(x,y+80));x+=im.width+30
    y+=H+110
img.save(os.path.join(out,"menu_y_guia.png"));print("hoja lista",img.size)
