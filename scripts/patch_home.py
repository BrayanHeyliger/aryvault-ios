# Parchea la portada en español: hreflang, datos estructurados, tarjetas de guías, selector de idioma. Idempotente.
import os,re,json,sys
ROOT=os.environ.get("OUT","/home/claude/aryvault-ios/docs")
BASE="https://brayanheyliger.github.io/aryvault-ios/"
p=os.path.join(ROOT,"index.html")
h=open(p,encoding="utf-8").read()
h=h.replace("site.css?v=5","site.css?v=6").replace("site.js?v=5","site.js?v=6")
# limpiar lo anterior
h=re.sub(r'<link rel="alternate"[^>]*>','',h)
h=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"(FAQPage|WebSite|Organization)".*?</script>','',h,flags=re.S)
h=re.sub(r'<a class="lang".*?</a>','',h,count=1)
h=h.replace(' &nbsp;·&nbsp; <a href="en/">English</a>','')
faq=re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',h)
ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in faq]},
    {"@context":"https://schema.org","@type":"WebSite","name":"AryVault","url":BASE,"inLanguage":["es","en"]},
    {"@context":"https://schema.org","@type":"Organization","name":"AryVault","url":BASE,"logo":BASE+"img/icon.png","email":"heyligermedia@gmail.com","founder":{"@type":"Person","name":"Brayan A. Heyliger"}}]
alt='<link rel="alternate" hreflang="es" href="%s"><link rel="alternate" hreflang="en" href="%sen/"><link rel="alternate" hreflang="x-default" href="%s">'%(BASE,BASE,BASE)
h=h.replace('</head>',alt+"".join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False) for x in ld)+'</head>',1)
h=h.replace('<div class="nr">','<div class="nr"><a class="lang" href="en/" hreflang="en" lang="en">EN</a>',1)
h=h.replace('<span><a href="guias/">','<span><a href="guias/">',1)
h=h.replace('&nbsp;·&nbsp; <a href="privacy.html">','&nbsp;·&nbsp; <a href="en/">English</a> &nbsp;·&nbsp; <a href="privacy.html">',1)
# tarjetas: 9 guías
G=[
("como-ocultar-fotos-en-iphone","Fotos · 5 min","Cómo ocultar fotos y videos en iPhone: 3 formas","Álbum Oculto, notas con candado y bóveda cifrada. Cuál conviene según lo que quieras proteger."),
("como-ocultar-fotos-en-android","Fotos · 5 min","Cómo ocultar fotos en Android: carpeta segura y otras opciones","Carpeta bloqueada, Carpeta segura de Samsung y apps de bóveda, y qué cambia si pasas a iPhone."),
("que-es-el-cifrado-aes-256","Seguridad · 4 min","Qué es el cifrado AES-256 y por qué importa","Explicado sin tecnicismos, y el punto débil que casi nadie menciona: la llave."),
("apps-calculadora-para-ocultar-fotos","Seguridad · 4 min","Apps “calculadora” para ocultar fotos: ¿son seguras?","Qué hacen de verdad, por qué un disfraz no es cifrado y cómo comprobarlo antes de confiarles tus fotos."),
("album-oculto-vs-boveda-cifrada","Comparativa · 4 min","Álbum Oculto de iPhone vs. bóveda cifrada","Qué protege cada uno, qué no, y cuándo necesitas un patrón distinto al de tu teléfono."),
("como-ocultar-documentos-en-iphone","Documentos · 5 min","Cómo guardar documentos privados en iPhone","Pasaporte, contratos y más: Archivos, notas bloqueadas o una bóveda cifrada."),
("que-pasa-con-tus-fotos-si-pierdes-el-iphone","Seguridad · 5 min","Qué pasa con tus fotos si pierdes el iPhone","Qué hacer en ese momento y cómo prepararte antes de que ocurra."),
("como-proteger-fotos-de-tus-hijos","Familia · 5 min","Cómo proteger las fotos de tus hijos en el teléfono","Qué compartir, qué guardar en privado y cómo evitar filtraciones por descuido."),
("que-hacer-si-alguien-toma-tu-iphone","Privacidad · 5 min","Qué hacer si alguien agarra tu iPhone","Pasos para que no vean tus fotos privadas, aunque conozcan tu código o usen tu cara."),
]
cards="".join('<a class="gc rv" style="--d:%d" href="guias/%s.html"><span class="tag">%s</span><h3>%s</h3><p>%s</p><span class="more">Leer guía</span></a>\n  '%(i%3,s,t,a,b) for i,(s,t,a,b) in enumerate(G))
more='<p style="text-align:center;margin:34px 0 0"><a class="more" href="guias/">Ver todas las guías →</a></p>'
h=re.sub(r'(<div class="gcards">).*?(</div>)(\s*(?:<p style="text-align:center;margin:34px 0 0">.*?</p>)?\s*</div></section>\s*\n<section class="dark" id="pro">)',lambda m:m.group(1)+"\n  "+cards+m.group(2)+"\n "+more+"\n</div></section>\n\n<section class=\"dark\" id=\"pro\">",h,flags=re.S)
open(p,"w",encoding="utf-8").write(h)
print("home ok",len(faq))
