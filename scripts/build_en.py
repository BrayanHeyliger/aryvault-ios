# Genera la versión en inglés (docs/en/) y las guías en inglés. Ejecutar después de build_guides.py
import os, re, json
ROOT=os.environ.get("OUT","/home/claude/aryvault-ios/docs")
BASE="https://brayanheyliger.github.io/aryvault-ios/"
APP="https://apps.apple.com/app/id6843023457"
DATE="2026-12-07"
home=open(os.path.join(ROOT,"index.html"),encoding="utf-8").read()
APPLE=re.search(r'<path d="(M12\.152[^"]+)"',home).group(1)
LOGO='<svg viewBox="0 0 24 24"><path d="%s"/></svg>'%APPLE

# ---------- portada en inglés ----------
R=[
('<html lang="es">','<html lang="en">'),
('<title>AryVault · Oculta tus fotos y videos con tu patrón (iPhone y iPad)</title>','<title>AryVault · Hide your photos and videos with your pattern (iPhone and iPad)</title>'),
('AryVault es una bóveda privada para iPhone y iPad: oculta fotos, videos, notas y contraseñas con cifrado AES-256 y tu patrón. Sin nube y sin cuentas.','AryVault is a private vault for iPhone and iPad: hide photos, videos, notes and passwords with AES-256 encryption and your own pattern. No cloud, no accounts.'),
('AryVault · Oculta tus fotos y videos con tu patrón','AryVault · Hide your photos and videos with your pattern'),
('Bóveda privada y cifrada para tus fotos, videos, notas y contraseñas. Sin nube. Sin cuentas.','Private, encrypted vault for your photos, videos, notes and passwords. No cloud. No accounts.'),
('Bóveda privada para ocultar fotos, videos, notas y contraseñas con cifrado AES-256 y un patrón.','Private vault to hide photos, videos, notes and passwords with AES-256 encryption and a pattern.'),
('"inLanguage":"es"','"inLanguage":"en"'),
('Cifrando tu bóveda…','Encrypting your vault…'),
('>Por qué<','>Why<'),('>Pruébalo<','>Try it<'),('>Funciones<','>Features<'),('>Guías<','>Guides<'),('>Soporte<','>Support<'),
('Bóveda privada · iPhone y iPad','Private vault · iPhone and iPad'),
('Oculta tus fotos y videos <span class="grad flow">con tu patrón</span>','Hide your photos and videos <span class="grad flow">with your pattern</span>'),
('Un patrón es la única llave. Todo se cifra en tu teléfono, sin nube y sin crear cuentas.','Your pattern is the only key. Everything is encrypted on your phone, with no cloud and no accounts.'),
('Protege <i>tus fotos</i>','Protect <i>your photos</i>'),
('Gratis para empezar','Free to start'),
('Pantalla principal de AryVault','AryVault home screen'),
('Dibuja tu patrón','Draw your pattern'),
('● BLOQUEADA · AES-256','● LOCKED · AES-256'),
('Cifrado AES-256','AES-256 encryption'),('>Sin nube<','>No cloud<'),('Foto del intruso','Intruder photo'),
('Cifrado fuerte con clave derivada de tu patrón.','Strong encryption, with a key derived from your pattern.'),
('>Cuentas<','>Accounts<'),('No pedimos correo ni contraseña.','We never ask for an email or password.'),
('Archivos en la nube','Files in the cloud'),('Todo se queda en tu dispositivo.','Everything stays on your device.'),
('Llave: tu patrón','Key: your pattern'),('Nadie más puede abrir tu bóveda.','Nobody else can open your vault.'),
('Lo que más preocupa','Top concerns'),
('Lo que la gente teme al esconder sus fotos, <span class="grad">resuelto</span>','What people fear when hiding their photos, <span class="grad">solved</span>'),
('Leímos lo que se busca en Google y lo que dicen las reseñas de otras apps. Estas son las cuatro dudas de siempre.','We read what people search for and what reviews of other apps say. These are the four usual worries.'),
('Perdí mis fotos al actualizar o cambiar de teléfono','I lost my photos after an update or a phone change'),
('Guarda un respaldo cifrado en iCloud o expórtalo, y tendrás un código de recuperación por si olvidas el patrón.','Save an encrypted backup to iCloud or export it, and keep a recovery code in case you forget your pattern.'),
('Apps con disfraz de calculadora','Calculator-disguised apps'),('AryVault · cifrado real AES-256','AryVault · real AES-256 encryption'),
('Mi app de calculadora solo esconde, no cifra','My calculator app only hides files, it doesn’t encrypt'),
('Un disfraz no protege. AryVault cifra cada archivo antes de guardarlo, así que sin tu patrón es ilegible.','A disguise is not protection. AryVault encrypts every file before saving it, so without your pattern it is unreadable.'),
('Alguien agarró mi teléfono y quiso entrar','Someone grabbed my phone and tried to get in'),
('Si fallan tu patrón, AryVault le toma una foto en silencio. Tú la ves después, con la hora del intento.','If your pattern is entered wrong, AryVault quietly takes their photo. You see it later, with the time of the attempt.'),
('Correo electrónico','Email'),('Crear contraseña','Create password'),('Solo dibuja tu patrón →','Just draw your pattern →'),
('No quiero abrir otra cuenta más','I don’t want yet another account'),
('No hay registro, ni correo, ni teléfono. Instalas, dibujas tu patrón y ya tienes tu bóveda.','No sign-up, no email, no phone number. Install, draw your pattern and your vault is ready.'),
('Cifrado en vivo','Live encryption'),
('Así se ve tu foto <span class="grad">sin tu patrón</span>','This is your photo <span class="grad">without your pattern</span>'),
('Cada archivo se convierte en datos ilegibles antes de guardarse. Solo tu patrón lo vuelve a abrir.','Every file becomes unreadable data before it is saved. Only your pattern opens it again.'),
('>Cifrar<','>Encrypt<'),('>Descifrar<','>Decrypt<'),
('Viaje a Cancún.jpg','Beach trip.jpg'),('Cumpleaños.mp4','Birthday.mp4'),('Contrato.pdf','Contract.pdf'),('Mis claves.txt','My passwords.txt'),
('Cifrando con AES-256…','Encrypting with AES-256…'),
('Dibuja un patrón y <span class="grad">abre la bóveda</span>','Draw a pattern and <span class="grad">open the vault</span>'),
('Así de simple es entrar a AryVault. Une cuatro puntos o más con tu dedo (o el mouse).','This is how simple it is to enter AryVault. Connect four dots or more with your finger (or mouse).'),
('Es una demostración: no guarda nada.','This is a demo: it saves nothing.'),
('Mi bóveda','My vault'),('Dibuja un patrón de 4 puntos o más','Draw a pattern of 4 dots or more'),
('Todo lo privado, <span class="grad">bajo llave</span>','Everything private, <span class="grad">under lock</span>'),
('Una sola app para guardar lo que no quieres que nadie más vea.','One app for everything you don’t want anyone else to see.'),
('Galería privada','Private gallery'),('Fotos y videos a salvo','Photos and videos kept safe'),
('Importa tus fotos y videos y quedan cifrados con tu patrón, antes de guardarse.','Import your photos and videos and they are encrypted with your pattern before they are saved.'),
('<b>Cámara dentro de la app.</b> Lo que fotografías se guarda directo en tu bóveda.','<b>Camera inside the app.</b> What you shoot goes straight into your vault.'),
('<b>Carpetas y buscador.</b> Encuentra cualquier cosa al instante.','<b>Folders and search.</b> Find anything instantly.'),
('<b>Documentos y escaneo.</b> Guarda PDF, contratos e identificaciones.','<b>Documents and scanning.</b> Store PDFs, contracts and IDs.'),
('Fotos y videos"','Photos and videos"'),
('Notas y contraseñas','Notes and passwords'),('Notas que nadie más lee','Notes nobody else reads'),
('Escribe con formato, guarda tus claves y graba notas de voz. Todo cifrado.','Write with formatting, keep your passwords and record voice notes. All encrypted.'),
('<b>Editor de notas</b> con formato, listas y fotos.','<b>Notes editor</b> with formatting, lists and photos.'),
('<b>Contraseñas seguras</b> siempre a la mano.','<b>Secure passwords</b> always at hand.'),
('<b>Notas de voz</b> protegidas con tu patrón.','<b>Voice notes</b> protected by your pattern.'),
('Notas cifradas','Encrypted notes'),
('>Seguridad<','>Security<'),
('Tu patrón es la <span class="grad">única llave</span>','Your pattern is the <span class="grad">only key</span>'),
('Nadie puede abrir tu bóveda sin él. Ni nosotros.','Nobody can open your vault without it. Not even us.'),
('<b>Foto del intruso.</b> Si alguien falla tu patrón, AryVault le toma una foto en silencio.','<b>Intruder photo.</b> If someone gets your pattern wrong, AryVault quietly takes their picture.'),
('<b>Una bóveda por cada parte de tu vida,</b> cada una con su propio patrón.','<b>A vault for every part of your life,</b> each with its own pattern.'),
('<b>Código de recuperación</b> por si olvidas tu patrón.','<b>Recovery code</b> in case you forget your pattern.'),
('Listo en <span class="grad">tres pasos</span>','Ready in <span class="grad">three steps</span>'),('Sin registro, sin esperas.','No sign-up, no waiting.'),
('<b>Dibuja tu patrón</b><span>Lo creas una vez. Es la llave que cifra tu bóveda.</span>','<b>Draw your pattern</b><span>You create it once. It is the key that encrypts your vault.</span>'),
('<b>Guarda lo privado</b><span>Fotos, videos, documentos, notas y contraseñas.</span>','<b>Store what’s private</b><span>Photos, videos, documents, notes and passwords.</span>'),
('<b>Solo tú lo abres</b><span>Si alguien lo intenta, te enteras con su foto.</span>','<b>Only you can open it</b><span>If someone tries, you find out with their photo.</span>'),
('Aprende a <span class="grad">proteger tu privacidad</span>','Learn to <span class="grad">protect your privacy</span>'),
('Respuestas claras a lo que más se pregunta sobre fotos privadas en iPhone.','Clear answers to the most common questions about private photos on iPhone.'),
('Empieza gratis. <span class="grad">Crece cuando quieras.</span>','Start free. <span class="grad">Grow when you want.</span>'),
('Con Pro quitas los límites y desbloqueas más funciones. Elige mensual, anual o un solo pago de por vida.','Pro removes the limits and unlocks more features. Choose monthly, yearly or a one-time lifetime payment.'),
('<h3>Gratis</h3><p>Tu bóveda cifrada, con límites de archivos y una bóveda extra.</p>','<h3>Free</h3><p>Your encrypted vault, with a file limit and one extra vault.</p>'),
('<p>Archivos sin límite, bóvedas ilimitadas, Face ID, modo coacción, apariencias y más.</p>','<p>Unlimited files, unlimited vaults, Face ID, duress mode, appearances and more.</p>'),
('<h3>Prueba de 7 días</h3><p>Los planes mensual y anual incluyen 7 días gratis. Cancela cuando quieras desde tu Apple ID.</p>','<h3>7-day trial</h3><p>Monthly and yearly plans include 7 free days. Cancel any time from your Apple ID.</p>'),
('Preguntas <span class="grad">frecuentes</span>','Frequently asked <span class="grad">questions</span>'),
('¿Necesitas ayuda? Escríbenos a','Need help? Write to us at'),
('¿Mis fotos y datos se suben a la nube?','Are my photos and data uploaded to the cloud?'),
('No. Todo se cifra y se guarda solo en tu dispositivo. No tenemos servidores con tus archivos ni cuentas de usuario.','No. Everything is encrypted and stored only on your device. We have no servers holding your files and no user accounts.'),
('¿Puedo recuperar mi patrón si lo olvido?','Can I recover my pattern if I forget it?'),
('Con tu código de recuperación sí. Guárdalo en un lugar seguro, lejos del teléfono. Sin el patrón ni el código, nadie puede abrir tu bóveda, ni nosotros: tus datos se cifran con tu patrón y no guardamos copias ni claves.','Yes, with your recovery code. Keep it somewhere safe, away from your phone. Without the pattern and the code, nobody can open your vault, not even us: your data is encrypted with your pattern and we keep no copies or keys.'),
('¿Puedo hacer un respaldo?','Can I make a backup?'),
('Sí. Desde Ajustes puedes guardar un respaldo cifrado en iCloud o exportarlo, y restaurarlo en otro dispositivo.','Yes. In Settings you can save an encrypted backup to iCloud or export it, and restore it on another device.'),
('¿Funciona en iPhone y iPad?','Does it work on iPhone and iPad?'),('Sí. AryVault está diseñada para los dos.','Yes. AryVault is designed for both.'),
('¿Cómo cancelo mi suscripción?','How do I cancel my subscription?'),
('Desde los ajustes de tu Apple ID, en Suscripciones. Si compraste el pago único, no hay nada que cancelar.','From your Apple ID settings, under Subscriptions. If you bought the one-time payment, there is nothing to cancel.'),
('¿Cómo restauro mis compras?','How do I restore my purchases?'),('En la pantalla de AryVault Pro, toca “Restaurar compras”.','On the AryVault Pro screen, tap “Restore purchases”.'),
('La solución a tu privacidad:<br>descarga AryVault','The answer to your privacy:<br>download AryVault'),
('Dibuja tu patrón, guarda lo que no quieres que vea nadie y duerme tranquilo. Para iPhone y iPad.','Draw your pattern, keep what nobody should see, and sleep easy. For iPhone and iPad.'),
('Política de privacidad','Privacy Policy'),('Términos de uso (EULA de Apple)','Terms of Use (Apple EULA)'),('>Contacto<','>Contact<'),
('¿Estás en la computadora? Escanea el código con la cámara de tu iPhone.','On a computer? Scan the code with your iPhone camera.'),
('Descargar en el App Store','Download on the App Store'),('>Descargar<','>Download<'),
('Descargar','Download'),
]
TICK_ES=["cómo ocultar fotos en iPhone","bloquear fotos con contraseña","álbum oculto seguro","guardar videos privados","notas con candado","guardar contraseñas en iPhone","carpeta secreta para fotos","app para esconder fotos","proteger documentos importantes","fotos privadas sin nube"]
TICK_EN=["how to hide photos on iPhone","lock photos with a password","secure hidden album","store private videos","locked notes","save passwords on iPhone","secret folder for photos","app to hide photos","protect important documents","private photos without cloud"]
en=home
en=re.sub(r'<a class="lang".*?</a>','',en,count=1)
en=re.sub(r'<link rel="alternate"[^>]*>','',en)
for a,b in sorted(R,key=lambda x:-len(x[0])): en=en.replace(a,b)
for a,b in zip(TICK_ES,TICK_EN): en=en.replace("<span>%s</span>"%a,"<span>%s</span>"%b)
# rutas relativas: la portada en inglés vive en /en/
en=re.sub(r'(href|src)="(img/|assets/)',r'\1="../\2',en)
en=en.replace('href="guias/"','href="guides/"').replace('href="privacy.html"','href="../privacy.html"')
en=en.replace('href="#"','href="./"')
# tarjetas de guías: reemplazar por las inglesas
GUIDES=[
("how-to-hide-photos-on-iphone","Photos · 5 min","How to hide photos and videos on iPhone: 3 ways","Hidden Album, locked notes and an encrypted vault. Which one fits what you want to protect."),
("what-is-aes-256-encryption","Security · 4 min","What is AES-256 encryption and why it matters for private photos","Plain-language explanation, and the weak spot almost nobody mentions: the key."),
("what-happens-to-your-photos-if-you-lose-your-iphone","Security · 5 min","What happens to your photos if you lose your iPhone","What to do right away, and how to prepare before it happens."),
]
cards="".join('<a class="gc rv" style="--d:%d" href="../en/guides/%s.html"><span class="tag">%s</span><h3>%s</h3><p>%s</p><span class="more">Read guide</span></a>'%(i,s,t,h,p) for i,(s,t,h,p) in enumerate(GUIDES))
cards=cards.replace('href="../en/guides/','href="guides/')
en=re.sub(r'<div class="gcards">.*?(<section class="dark" id="pro">)',lambda m:'<div class="gcards">\n  '+cards+'\n </div>\n <p style="text-align:center;margin:34px 0 0"><a class="more" href="guides/">See all guides →</a></p>\n</div></section>\n\n'+m.group(1),en,flags=re.S)
# metas
en=en.replace('<link rel="canonical" href="%s">'%BASE,'<link rel="canonical" href="%sen/">'%BASE)
en=re.sub(r'<script type="application/ld\+json">.*?</script>\s*','',en,flags=re.S)
en=en.replace('og:image','og:locale" content="en_US"><meta property="og:image',1) if False else en
faq=re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',en)
ld=[{"@context":"https://schema.org","@type":"SoftwareApplication","name":"AryVault","operatingSystem":"iOS, iPadOS","applicationCategory":"UtilitiesApplication","description":"Private vault to hide photos, videos, notes and passwords with AES-256 encryption and a pattern.","url":BASE+"en/","inLanguage":"en","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}},
    {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in faq]}]
alt='<link rel="alternate" hreflang="es" href="%s"><link rel="alternate" hreflang="en" href="%sen/"><link rel="alternate" hreflang="x-default" href="%s">'%(BASE,BASE,BASE)
en=en.replace('</head>',alt+"".join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False) for x in ld)+'</head>',1)
# selector de idioma
en=en.replace('<div class="nr">','<div class="nr"><a class="lang" href="../" hreflang="es" lang="es">ES</a>',1)
en=en.replace('<span><a href="guides/">','<span><a href="../">Español</a> &nbsp;·&nbsp; <a href="guides/">',1)
en=en.replace('assets/site.js?v=6"','assets/site.js?v=6"')
os.makedirs(ROOT+"/en/guides",exist_ok=True)
open(ROOT+"/en/index.html","w",encoding="utf-8").write(en)

# ---------- guías en inglés ----------
def btn(cls,txt): return '<a class="btn %s" href="%s">%s%s</a>'%(cls,APP,LOGO,txt)
MODE=re.search(r'<button class="mode".*?</button>',home,re.S).group(0)
NAV='''<nav class="top"><div class="wrap">
 <a class="brand" href="../"><img src="../../img/icon.png" alt="">AryVault</a>
 <ul><li><a href="../#preocupaciones">Why</a></li><li><a href="../#prueba">Try it</a></li><li><a href="../#funciones">Features</a></li><li><a href="./">Guides</a></li><li><a href="../#soporte">Support</a></li></ul>
 <div class="nr"><a class="btn sm" href="%s">%s Download</a>%s</div>
</div></nav>'''%(APP,LOGO,MODE)
FOOT='''<footer><div class="wrap">
 <span>© 2026 AryVault · Brayan A. Heyliger</span>
 <span><a href="../">Home</a> &nbsp;·&nbsp; <a href="./">Guides</a> &nbsp;·&nbsp; <a href="../../privacy.html">Privacy Policy</a> &nbsp;·&nbsp; <a href="mailto:heyligermedia@gmail.com">Contact</a></span>
</div></footer>'''
def head(t,d,u,ld,alt=""):
    return '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%s · AryVault</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">%s
<meta name="apple-itunes-app" content="app-id=6843023457">
<meta property="og:type" content="article"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%simg/lobby.jpg">
<link rel="icon" href="../../img/icon.png"><link rel="apple-touch-icon" href="../../img/icon.png">
<script>var t="dark";try{t=localStorage.getItem("av")||"dark"}catch(e){}document.documentElement.dataset.theme=t</script>
<link rel="stylesheet" href="../../assets/site.css?v=6">
<noscript><style>.rv{opacity:1!important;transform:none!important}</style></noscript>
%s
</head><body><div id="bar"></div>
'''%(t,d,u,alt,t,d,u,BASE,ld)
CTA='''<div class="art" style="padding-top:0"><div class="cta-end rv z">
 <div class="mini"><div class="pad" id="finalpad"></div></div>
 <h2>The answer: AryVault</h2>
 <p>Draw your pattern and keep your photos, videos, notes and passwords encrypted. No cloud, no accounts.</p>
 <a class="btn lg wh pulse" href="%s">%sDownload on the App Store</a>
</div></div>'''%(APP,LOGO)
EG=[]
def eg(slug,es,title,desc,tag,mins,intro,body,faq):
    EG.append(dict(slug=slug,es=es,title=title,desc=desc,tag=tag,mins=mins,intro=intro,body=body,faq=faq))

eg("how-to-hide-photos-on-iphone","como-ocultar-fotos-en-iphone",
"How to hide photos and videos on iPhone: 3 ways (and which is safest)",
"Learn to hide photos and videos on your iPhone with the Hidden Album, locked notes or an encrypted vault with your own pattern.",
"Photos",5,
"Hiding a photo on iPhone takes seconds, but not every method protects the same way. Here is what each one does, where it falls short and when to use it.",
"""
<h2>1. The Hidden Album in Photos</h2>
<p>It is built into your iPhone. It removes the photo from the main gallery and puts it in a separate album.</p>
<ol>
<li>Open <strong>Photos</strong> and press and hold the photo or video.</li>
<li>Tap <strong>Hide</strong> and confirm.</li>
<li>To see it again: <strong>Albums → Utilities → Hidden</strong>.</li>
</ol>
<p>On iOS 16 or later, that album opens with Face ID, Touch ID or your passcode. It stops people from seeing the photo while flipping through your gallery. Its limit: <strong>the key is the same one that unlocks your iPhone</strong>. Anyone who knows your passcode can open it.</p>

<h2>2. A locked note</h2>
<p>The Notes app lets you add photos to a note and lock it with a password or Face ID: open the note, tap the more-options button and choose <strong>Lock</strong>.</p>
<p>It works for a few photos and text. For a big gallery with videos it gets clumsy, because it was not designed for that.</p>

<h2>3. An encrypted vault with your own pattern</h2>
<p>A vault app stores your files <em>inside it</em> and encrypts them. It opens with a key you choose, different from your phone’s. It is the safest option when someone could know your passcode or use your iPhone.</p>
<div class="call"><b>With AryVault</b><p>You draw a pattern, import your photos and videos, and they are encrypted with AES-256. No accounts and no cloud.</p>%s</div>
<ol>
<li>Download the app and draw your pattern (keep the recovery code away from your phone).</li>
<li>Import the photos and videos you want to protect.</li>
<li>Check that they open and that videos play.</li>
<li>Delete the originals from Photos and empty <strong>Recently Deleted</strong>, where they stay for 30 days.</li>
</ol>

<h2>Which one to choose</h2>
<table class="cmp"><tr><th>If you want…</th><th>Use</th></tr>
<tr><td>To take photos out of the main view, without fuss</td><td>Hidden Album</td></tr>
<tr><td>To keep text with a few photos</td><td>Locked note</td></tr>
<tr><td>To protect photos and videos even if someone knows your passcode</td><td>Encrypted vault with its own pattern</td></tr></table>

<h2>The most common mistake: hiding doesn’t delete the copies</h2>
<p>A photo can also exist in iCloud Photos, shared albums, chats or other apps. Hiding the original does not touch those copies. Before you consider something protected, check where else it is.</p>
""" % btn("sm","Try AryVault"),
[("Are hidden photos deleted from the iPhone?","No. The Hidden Album only takes them out of the main gallery; they stay stored on the phone."),
 ("Can I hide videos the same way as photos?","Yes. Both the Hidden Album and a vault such as AryVault store photos and videos.")])

eg("what-is-aes-256-encryption","que-es-el-cifrado-aes-256",
"What is AES-256 encryption and why it matters for private photos",
"AES-256 explained without jargon: what it protects, why it is considered very secure and why the key (your pattern or password) matters most.",
"Security",4,
"Many apps say they use AES-256. Here is what that means, what it really guarantees and the weak spot almost nobody mentions.",
"""
<h2>What AES-256 is</h2>
<p>AES is an encryption standard used by governments, banks and messaging apps. It turns your files into unreadable data using a 256-bit <strong>key</strong>. Without that key, the file is noise.</p>
<p>No practical way is known to break AES-256 by trying keys one by one: the number of combinations is astronomical. That is why it is considered very secure when properly implemented.</p>

<h2>What matters: where the key comes from</h2>
<p>Encryption is only as strong as the way the key is obtained. In an app for everyday people, the key is <em>derived</em> from something you remember: a pattern, a PIN or a password. That is much shorter than 256 bits, so it is the real weak link.</p>
<p>To compensate, a derivation function (such as PBKDF2) repeats the calculation hundreds of thousands of times. That makes every guess at your pattern cost an attacker far more time.</p>

<h2>What to demand from an app</h2>
<ul>
<li>That it encrypts files, not just hides or renames them.</li>
<li>That the key comes from something of yours, with no copy on a server.</li>
<li>That it uses a modern mode such as AES-GCM, which also detects tampering.</li>
<li>That it is clear about what happens if you forget the key.</li>
</ul>
<div class="call"><b>How AryVault does it</b><p>It encrypts with AES-256-GCM and derives the key from your pattern with PBKDF2 and 200,000 iterations. Everything happens on your device, with no accounts or servers. That is why, without your pattern or recovery code, nobody can open the vault, not even us.</p>%s</div>

<h2>What encryption doesn’t solve</h2>
<p>If someone sees your screen while you draw the pattern, or you keep the same photos elsewhere unprotected, encryption doesn’t help. It is one piece of security, not all of it.</p>
""" % btn("sm","Download AryVault"),
[("Can AES-256 be broken?","No practical method is known to break AES-256 by trying every key. Real attacks usually target the password or pattern, not the algorithm."),
 ("What happens if I forget my pattern?","If encryption happens on your device, nobody can recover it for you. In AryVault you need the recovery code shown when you create the vault.")])

eg("what-happens-to-your-photos-if-you-lose-your-iphone","que-pasa-con-tus-fotos-si-pierdes-el-iphone",
"What happens to your photos if you lose your iPhone",
"If you lose your iPhone, your photos can be exposed or lost. What to do right away and how to prepare ahead of time.",
"Security",5,
"Losing your iPhone is scary because of what is inside. With a few steps taken in time, your photos are neither lost nor in the hands of whoever finds it.",
"""
<h2>Before you lose it: prepare</h2>
<ol>
<li>Turn on <strong>Find My iPhone</strong> in Settings → your name → Find My.</li>
<li>Use a long passcode instead of a four-digit one.</li>
<li>Back up your photos and important files.</li>
<li>Protect the most private items with a key different from your phone’s.</li>
</ol>

<h2>If you already lost it</h2>
<ol>
<li>Go to <strong>icloud.com/find</strong> or use another Apple device.</li>
<li>Turn on <strong>Lost Mode</strong>: it locks the device and shows a message with your contact.</li>
<li>If you think it won’t come back, use <strong>Erase This iPhone</strong>.</li>
<li>Tell your carrier to suspend the line and change important passwords.</li>
</ol>

<h2>What the finder can see</h2>
<p>With the phone locked and a solid passcode, access is hard. But if it is found unlocked, or someone knows your passcode, the gallery is open. A vault with its own key adds a second barrier.</p>
<div class="call"><b>A second key with AryVault</b><p>Your important photos and videos stay encrypted with your pattern. The app also locks itself after a while without use. No accounts, no cloud.</p>%s</div>

<h2>Don’t just protect your photos, back them up</h2>
<p>Protecting is not the same as backing up. If you lose the iPhone and there is no copy, the photos go with it. In AryVault you can export an encrypted backup and keep it in iCloud Drive: it stays protected by your pattern.</p>
""" % btn("sm","Download AryVault"),
[("Can I recover my photos if I lose my iPhone?","Only if you had a backup. iCloud Photos or an encrypted backup stored elsewhere lets you restore them on another device."),
 ("Does erasing the iPhone remotely delete the photos on the lost phone?","Yes, remote erase deletes the device’s data the next time it connects to the internet. That is why you should have a backup first.")])

for g in EG:
    u=BASE+"en/guides/%s.html"%g["slug"]
    a={"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"inLanguage":"en","datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":u,"author":{"@type":"Person","name":"Brayan A. Heyliger"},"publisher":{"@type":"Organization","name":"AryVault","logo":{"@type":"ImageObject","url":BASE+"img/icon.png"}},"image":BASE+"img/lobby.jpg"}
    f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in g["faq"]]}
    ld="".join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False) for x in (a,f))
    alt='<link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="es" href="%sguias/%s.html">'%(u,BASE,g["es"])
    others=[o for o in EG if o is not g]
    rel="".join('<a href="%s.html">%s</a>'%(o["slug"],o["title"]) for o in others)
    faq="<h2>Frequently asked questions</h2>"+"".join("<details><summary>%s</summary><p>%s</p></details>"%(q,r) for q,r in g["faq"])
    h=head(g["title"],g["desc"],u,ld,alt)+NAV+'''
<article class="art">
 <div class="crumb"><a href="../">Home</a> › <a href="./">Guides</a></div>
 <div class="meta"><span>%s</span><span style="background:none;color:var(--mu);padding:5px 0">%d min read · Updated Dec 7, 2026</span></div>
 <h1>%s</h1>
 <p class="intro">%s</p>
 %s
 %s
</article>
%s
<aside class="rel"><h3>You may also like</h3>%s</aside>
%s
<script src="../../assets/site.js?v=6"></script></body></html>'''%(g["tag"],g["mins"],g["title"],g["intro"],g["body"],faq,CTA,rel,FOOT)
    open(ROOT+"/en/guides/%s.html"%g["slug"],"w",encoding="utf-8").write(h)

cards="".join('<a class="gc rv" style="--d:%d" href="%s.html"><span class="tag">%s · %d min</span><h3>%s</h3><p>%s</p><span class="more">Read guide</span></a>'%(i%3,g["slug"],g["tag"],g["mins"],g["title"],g["desc"]) for i,g in enumerate(EG))
hub=head("Privacy guides for iPhone: photos, videos and passwords","Clear guides to hide photos and videos on iPhone, protect your privacy and choose a secure encrypted vault.",BASE+"en/guides/","")+NAV+'''
<main class="hub"><div class="wrap">
 <div class="center"><span class="pill">Guides</span><h1 style="margin-top:18px;font-size:clamp(34px,5vw,56px)">Guides to <span class="grad">protect your privacy</span></h1><p class="sub">Simple answers to what people ask most about private photos, vaults and security on iPhone.</p></div>
 <div class="gcards">%s</div>
</div></main>
<div class="art" style="max-width:1120px;padding-bottom:70px"><div class="cta-end rv z"><div class="mini"><div class="pad" id="finalpad"></div></div><h2>The answer: AryVault</h2><p>A vault with your pattern, encrypted and without accounts. For iPhone and iPad.</p><a class="btn lg wh pulse" href="%s">%sDownload on the App Store</a></div></div>
%s
<script src="../../assets/site.js?v=6"></script></body></html>'''%(cards,APP,LOGO,FOOT)
open(ROOT+"/en/guides/index.html","w",encoding="utf-8").write(hub)
print("en ok",len(EG))

# sitemap: añadir las páginas en inglés
sp=os.path.join(ROOT,"sitemap.xml")
sm=open(sp).read()
if "/en/" not in sm:
    add="".join("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n"%(BASE,x,DATE) for x in ["en/","en/guides/"]+["en/guides/%s.html"%g["slug"] for g in EG])
    open(sp,"w").write(sm.replace("</urlset>",add+"</urlset>"))
