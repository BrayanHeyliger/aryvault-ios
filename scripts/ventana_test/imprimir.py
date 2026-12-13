# Escribe las hojas en el registro como texto (base64), para poder verlas desde la pagina del build.
import sys,os,base64,io,glob
from PIL import Image
out=sys.argv[1]
for p in sorted(glob.glob(os.path.join(out,"hoja_*.png"))):
    im=Image.open(p).convert("RGB")
    if im.width>1100: im=im.resize((1100,int(im.height*1100/im.width)))
    b=io.BytesIO(); im.save(b,"JPEG",quality=72); s=base64.b64encode(b.getvalue()).decode()
    n=os.path.basename(p)[:-4]
    print("IMGINICIO "+n)
    for i in range(0,len(s),2000): print("IMGL "+s[i:i+2000])
    print("IMGFIN "+n, len(s))
