import os, json
ROOT=os.environ.get("OUT","/home/claude/aryvault-ios/docs")
BASE="https://brayanheyliger.github.io/aryvault-ios/"
APP="https://apps.apple.com/app/id6843023457"
APPLE='M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701'
LOGO='<svg viewBox="0 0 24 24"><path d="%s"/></svg>'%APPLE
DATE="2026-12-07"

def btn(cls="",txt="Descargar en el App Store"):
    return '<a class="btn %s" href="%s">%s%s</a>'%(cls,APP,LOGO,txt)

G=[]
def guide(slug,title,desc,tag,mins,intro,body,faq=None):
    G.append(dict(slug=slug,title=title,desc=desc,tag=tag,mins=mins,intro=intro,body=body,faq=faq or []))

guide("como-ocultar-fotos-en-iphone",
"Cómo ocultar fotos y videos en iPhone: 3 formas (y cuál es más segura)",
"Aprende a ocultar fotos y videos en tu iPhone con el Álbum Oculto, notas bloqueadas o una bóveda cifrada con patrón. Compara y elige la más segura.",
"Fotos",5,
"Ocultar una foto en iPhone toma segundos, pero no todas las formas protegen igual. Esto es lo que hace cada una, sus límites y cuándo conviene usarla.",
"""
<h2>1. El Álbum Oculto de Fotos</h2>
<p>Es lo que ya trae tu iPhone. Saca la foto de la galería principal y la guarda en un álbum aparte.</p>
<ol>
<li>Abre <strong>Fotos</strong> y mantén pulsada la foto o el video.</li>
<li>Toca <strong>Ocultar</strong> y confirma.</li>
<li>Para verla de nuevo: <strong>Álbumes → Utilidades → Oculto</strong>.</li>
</ol>
<p>En iOS 16 o posterior, ese álbum se abre con Face ID, Touch ID o el código del teléfono. Sirve para que nadie la vea de pasada mientras hojea tu galería. Su límite: <strong>la llave es la misma que desbloquea tu iPhone</strong>. Quien conozca tu código, o te lo pida prestado ya desbloqueado, entra.</p>

<h2>2. Una nota bloqueada</h2>
<p>La app Notas permite añadir fotos a una nota y bloquearla con contraseña o Face ID: abre la nota, toca el botón de más opciones y elige <strong>Bloquear</strong>.</p>
<p>Funciona bien para pocas fotos y texto. Para una galería grande, con videos, se vuelve incómodo, porque no está pensada para eso.</p>

<h2>3. Una bóveda cifrada con tu propio patrón</h2>
<p>Una app de bóveda guarda tus archivos <em>dentro de ella</em> y los cifra. Se abre con una llave que tú eliges, distinta de la del teléfono. Es la opción más segura cuando alguien podría conocer tu código o usar tu iPhone.</p>
<div class="call"><b>Con AryVault</b><p>Dibujas un patrón, importas tus fotos y videos, y quedan cifrados con AES-256. No hay cuentas ni nube.</p>%s</div>
<ol>
<li>Descarga la app y dibuja tu patrón (guarda el código de recuperación fuera del teléfono).</li>
<li>Importa las fotos y videos que quieras proteger.</li>
<li>Comprueba que se abren y que los videos se reproducen.</li>
<li>Borra los originales de Fotos y vacía <strong>Eliminados recientemente</strong>, donde se quedan 30 días.</li>
</ol>

<h2>Cuál elegir</h2>
<table class="cmp"><tr><th>Si quieres…</th><th>Usa</th></tr>
<tr><td>Quitar fotos de la vista general, sin complicarte</td><td>Álbum Oculto</td></tr>
<tr><td>Guardar texto con unas pocas fotos</td><td>Nota bloqueada</td></tr>
<tr><td>Proteger fotos y videos aunque alguien conozca tu código</td><td>Bóveda cifrada con patrón propio</td></tr></table>

<h2>El error más común: ocultar no borra las copias</h2>
<p>Una foto puede existir también en iCloud Fotos, en álbumes compartidos, en chats o en otras apps. Ocultar la original no toca esas copias. Antes de dar algo por protegido, revisa dónde más está.</p>
""" % btn("sm","Probar AryVault"),
[("¿Las fotos ocultas se borran del iPhone?","No. El Álbum Oculto solo las saca de la galería principal; siguen guardadas en el teléfono."),
 ("¿Puedo ocultar videos igual que fotos?","Sí. Tanto el Álbum Oculto como una bóveda como AryVault guardan fotos y videos.")])

guide("apps-calculadora-para-ocultar-fotos",
"Apps “calculadora” para ocultar fotos: ¿son seguras?",
"Las apps calculadora para esconder fotos parecen discretas, pero un disfraz no es cifrado. Qué revisar antes de confiarles tus archivos privados.",
"Seguridad",4,
"Una calculadora que en realidad guarda tus fotos suena ingeniosa. Pero esconder una app y proteger tus archivos son dos cosas distintas.",
"""
<h2>Cómo funcionan</h2>
<p>La app se ve como una calculadora normal. Si escribes tu código y pulsas “=”, se abre la galería secreta. Es un disfraz de la pantalla de entrada.</p>

<h2>El problema: disfraz no es cifrado</h2>
<p>Lo importante es qué pasa con los archivos <em>por dentro</em>. Algunas de estas apps solo los esconden y no los cifran, y reseñas técnicas de al menos una de ellas lo señalan. Si los archivos quedan guardados tal cual, alguien con acceso a una copia de seguridad del teléfono o a herramientas forenses podría leerlos sin saber tu código.</p>
<p>Además, un icono de calculadora que no se usa como calculadora puede llamar más la atención de lo que piensas.</p>

<h2>Cómo comprobarlo antes de instalar</h2>
<ul>
<li><strong>¿Dice qué cifrado usa?</strong> Busca “AES-256” u otro estándar explicado, no solo “seguro” o “protegido”.</li>
<li><strong>¿Pide cuenta o correo?</strong> Cuantos menos datos entregues, menos puede filtrarse.</li>
<li><strong>¿Qué pasa si olvidas el código?</strong> Una app seria tiene un método de recuperación claro.</li>
<li><strong>¿Sube tus archivos a su nube?</strong> Lee la política de privacidad. Si no lo necesitas, mejor que no.</li>
<li><strong>¿Hay respaldo?</strong> Sin él, un cambio de teléfono puede costarte todo.</li>
</ul>

<div class="call"><b>Qué hace distinto AryVault</b><p>Cifra cada archivo con AES-256 usando tu patrón, no pide cuenta, no usa nube y toma una foto a quien falle tu patrón.</p>%s</div>

<h2>Entonces, ¿sirve un disfraz?</h2>
<p>Como capa extra, puede ayudar. Como única protección, no. Lo que realmente te protege es el cifrado y una llave que solo tú conoces.</p>
""" % btn("sm","Descargar AryVault"),
[("¿Las apps calculadora cifran mis fotos?","Depende de la app. Algunas solo esconden los archivos. Antes de instalar, comprueba si explican qué cifrado usan."),
 ("¿Qué es mejor, calculadora o bóveda con patrón?","Una bóveda que cifre de verdad y tenga recuperación protege mejor que un simple disfraz.")])

guide("album-oculto-vs-boveda-cifrada",
"Álbum Oculto de iPhone vs. bóveda cifrada: diferencias",
"¿Basta con el Álbum Oculto de iPhone? Comparamos llave, cifrado, respaldo y foto del intruso frente a una bóveda cifrada con patrón propio.",
"Comparativa",4,
"Los dos esconden fotos, pero protegen de forma distinta. Esta comparación te ayuda a decidir si te alcanza lo que ya trae tu iPhone.",
"""
<table class="cmp">
<tr><th></th><th>Álbum Oculto</th><th>Bóveda cifrada (AryVault)</th></tr>
<tr><td><strong>Cómo se abre</strong></td><td>Con Face ID, Touch ID o el código del iPhone</td><td>Con un patrón propio, distinto al del teléfono</td></tr>
<tr><td><strong>Si alguien conoce tu código</strong></td><td>Puede entrar</td><td>No puede, necesita tu patrón</td></tr>
<tr><td><strong>Cifrado propio de cada archivo</strong></td><td>No tiene una capa aparte</td><td>Sí, AES-256</td></tr>
<tr><td><strong>Aviso de intentos fallidos</strong></td><td>No</td><td>Foto del intruso</td></tr>
<tr><td><strong>Respaldo</strong></td><td>Con tu iCloud Fotos, si lo usas</td><td>Cifrado en iCloud o exportación</td></tr>
<tr><td><strong>Notas, contraseñas, documentos</strong></td><td>Solo fotos y videos</td><td>Todo en un mismo lugar</td></tr>
<tr><td><strong>Cuentas</strong></td><td>Tu Apple ID</td><td>Ninguna</td></tr>
</table>

<h2>Cuándo te alcanza el Álbum Oculto</h2>
<p>Si solo quieres que ciertas fotos no salgan cuando alguien hojea tu galería o te la pide para ver otra cosa, es una solución rápida y gratuita.</p>

<h2>Cuándo conviene una bóveda</h2>
<ul>
<li>Alguien conoce tu código del iPhone o convive contigo.</li>
<li>Guardas documentos, contratos o identificaciones.</li>
<li>Quieres notas y contraseñas cifradas junto a tus fotos.</li>
<li>Quieres enterarte si alguien intenta entrar.</li>
</ul>

<div class="call"><b>Una llave solo tuya</b><p>En AryVault, tu patrón es la única llave. Ni nosotros podemos abrir tu bóveda.</p>%s</div>
""" % btn("sm","Probar AryVault"),
[("¿El Álbum Oculto está cifrado?","Está protegido por la autenticación del teléfono, pero no tiene una llave propia como la de una bóveda con patrón."),
 ("¿Puedo usar los dos a la vez?","Sí, pero si usas una bóveda lo normal es mover ahí lo privado y vaciar el Álbum Oculto.")])

guide("como-poner-contrasena-a-fotos-en-iphone",
"Cómo poner contraseña a tus fotos en iPhone",
"Opciones reales para proteger fotos con contraseña en iPhone: Face ID por app, notas bloqueadas, Tiempo en pantalla y una bóveda con llave propia.",
"Tutorial",4,
"iOS no deja poner una contraseña propia solo a tu galería de Fotos. Pero sí hay formas de acercarte, y una que lo resuelve del todo.",
"""
<h2>Opción 1: Face ID para abrir apps (iOS 18 o posterior)</h2>
<p>Las versiones recientes de iOS permiten pedir Face ID para abrir ciertas apps: mantén pulsado el icono y busca la opción de requerir Face ID. Revisa en tu iPhone si tu versión lo permite para la app Fotos. Sigue usando la identidad del teléfono, así que no te da una llave aparte.</p>

<h2>Opción 2: Notas con contraseña</h2>
<p>Crea una nota, añade las fotos y bloquéala con <strong>Bloquear</strong>. Puedes usar una contraseña de Notas distinta a la del teléfono. Es útil con pocas fotos.</p>

<h2>Opción 3: truco de Tiempo en pantalla</h2>
<p>En Ajustes → Tiempo en pantalla puedes poner un límite de uso a la app Fotos y proteger los cambios con un código. Es un rodeo, no un cifrado: ayuda contra curiosos, no contra alguien que conozca el código.</p>

<h2>Opción 4: una bóveda con su propia llave</h2>
<p>Una app de bóveda tiene su contraseña o patrón independiente, y cifra los archivos. Así, aunque alguien desbloquee tu iPhone, no entra a tus fotos privadas.</p>
<div class="call"><b>AryVault</b><p>Tu patrón cifra tus fotos, videos, notas y contraseñas. Sin cuentas, sin nube. Hay código de recuperación si lo olvidas.</p>%s</div>

<h2>Consejos para elegir bien tu llave</h2>
<ul>
<li>No uses el mismo código que desbloquea tu iPhone.</li>
<li>Evita patrones obvios, como una “L” o un círculo.</li>
<li>Guarda el código de recuperación fuera del teléfono.</li>
</ul>
""" % btn("sm","Descargar AryVault"),
[("¿Puedo bloquear solo la app Fotos con otra contraseña?","iOS no ofrece una contraseña independiente para Fotos. Para tener una llave propia, usa una bóveda."),
 ("¿Qué pasa si olvido la contraseña de la bóveda?","En AryVault puedes recuperar el acceso con tu código de recuperación. Sin él ni el patrón, nadie puede abrirla.")])

guide("que-hacer-si-alguien-toma-tu-iphone",
"Qué hacer si alguien agarra tu iPhone: protege tus fotos privadas",
"Pasos para que no vean tus fotos privadas si alguien usa tu iPhone, conoce tu código o te lo roban: código fuerte, protección de dispositivo robado y bóveda.",
"Privacidad",5,
"Prestar el teléfono, olvidarlo en una mesa o que te lo roben. Prepararte antes cuesta minutos y te ahorra mucho.",
"""
<h2>Antes: deja el iPhone listo</h2>
<ol>
<li><strong>Usa un código largo.</strong> En Ajustes → Face ID y código → Cambiar código → Opciones de código, elige uno de seis dígitos o alfanumérico.</li>
<li><strong>Activa la protección de dispositivo robado</strong> (iOS 17.3 o posterior), en Ajustes → Face ID y código. Pide Face ID y una espera extra para cambios sensibles fuera de tus lugares habituales.</li>
<li><strong>Oculta las vistas previas</strong> de notificaciones en la pantalla bloqueada.</li>
<li><strong>No compartas tu código.</strong> Es la llave de casi todo en tu teléfono.</li>
</ol>

<h2>Que tus fotos privadas no dependan de ese código</h2>
<p>Si guardas lo privado en una bóveda con un patrón propio, desbloquear tu iPhone no basta para ver esas fotos. Y si alguien prueba patrones a ciegas, AryVault puede <strong>tomarle una foto en silencio</strong> para que sepas quién fue y cuándo.</p>
<div class="call"><b>Foto del intruso</b><p>Cada intento fallido queda registrado con una foto y la hora. Tú la ves después.</p>%s</div>

<h2>Si ya pasó</h2>
<ul>
<li>Usa <strong>Buscar</strong> desde otro dispositivo o iCloud.com para activar el modo perdido.</li>
<li>Cambia la contraseña de tu Apple ID.</li>
<li>Avisa a tu operador para bloquear la línea.</li>
<li>Revisa qué copias de tus fotos existen en otros sitios (iCloud, chats).</li>
</ul>
""" % btn("sm","Descargar AryVault"),
[("¿Qué hago si alguien conoce mi código del iPhone?","Cámbialo y guarda lo privado en una bóveda con un patrón distinto, para que ese código no abra tus fotos."),
 ("¿AryVault avisa si alguien intenta entrar?","Sí. Si alguien falla tu patrón, toma una foto en silencio y la guarda con la hora.")])

guide("no-perder-fotos-al-cambiar-de-iphone",
"Cómo no perder tus fotos privadas al cambiar de iPhone",
"Una de las quejas más repetidas con las apps de bóveda es perder las fotos. Aprende a respaldar, guardar tu código y migrar sin riesgo.",
"Respaldo",4,
"Las bóvedas guardan tus archivos solo en tu dispositivo. Eso es bueno para tu privacidad, pero exige un plan: sin respaldo, un teléfono nuevo o una reinstalación pueden dejarte sin nada.",
"""
<h2>Por qué se pierden</h2>
<p>Si una app guarda todo de forma local y no existe una copia, borrar la app, restablecer el teléfono o cambiar de iPhone puede llevarse los archivos. No es un fallo raro: es de las quejas más repetidas en reseñas de apps de este tipo.</p>

<h2>Lista de seguridad</h2>
<ol>
<li><strong>Haz un respaldo antes de actualizar o cambiar de teléfono.</strong> En AryVault, desde Ajustes guardas un respaldo cifrado en iCloud o lo exportas.</li>
<li><strong>Guarda tu código de recuperación fuera del teléfono.</strong> En papel o en un gestor de contraseñas.</li>
<li><strong>Comprueba que todo se abre</strong> antes de borrar los originales de tu galería.</li>
<li><strong>No elimines la app</strong> hasta confirmar que el respaldo existe.</li>
<li><strong>En el teléfono nuevo, restaura</strong> el respaldo antes de empezar de cero.</li>
</ol>

<div class="call"><b>Respaldo sin sacrificar privacidad</b><p>El respaldo de AryVault es cifrado, y tu patrón sigue siendo la única llave. Sin cuentas ni nube propia.</p>%s</div>

<h2>Lo que nunca debes hacer</h2>
<ul>
<li>Borrar tus fotos originales sin haber verificado la copia.</li>
<li>Guardar el código de recuperación solo en el mismo teléfono.</li>
<li>Restablecer el teléfono sin comprobar antes que tu respaldo existe.</li>
</ul>
""" % btn("sm","Descargar AryVault"),
[("¿Puedo pasar mi bóveda a otro iPhone?","Sí. Guarda un respaldo cifrado en iCloud o exporta, y restáuralo en el dispositivo nuevo."),
 ("¿Qué pasa si pierdo el patrón y el código?","Nadie puede abrir tu bóveda, ni nosotros. Por eso conviene guardar el código de recuperación con cuidado.")])

guide("como-ocultar-fotos-en-android",
"Cómo ocultar fotos en Android: carpeta segura y otras opciones",
"Tres formas de ocultar fotos y videos en Android (Carpeta bloqueada de Google Fotos, Carpeta segura de Samsung y apps de bóveda) y qué cambia si pasas a iPhone.",
"Fotos",5,
"Android trae opciones para esconder fotos, y cada una protege distinto. Aquí tienes cómo usarlas, sus límites y qué hacer si algún día cambias a iPhone.",
"""
<h2>1. Carpeta bloqueada de Google Fotos</h2>
<p>Google Fotos incluye una <strong>Carpeta bloqueada</strong> que se abre con el bloqueo de pantalla de tu teléfono (huella, rostro, PIN o patrón). Las fotos que guardas ahí no aparecen en la cuadrícula principal ni en las búsquedas.</p>
<ol>
<li>Abre <strong>Google Fotos</strong> y toca <strong>Biblioteca → Utilidades</strong>.</li>
<li>Entra en <strong>Carpeta bloqueada</strong> y sigue los pasos para activarla.</li>
<li>Mueve las fotos y videos que quieras proteger.</li>
</ol>
<p>Su límite: la llave es el bloqueo de tu teléfono. Si alguien lo conoce, también abre la carpeta.</p>

<h2>2. Carpeta segura en teléfonos Samsung</h2>
<p>Los Galaxy traen una <strong>Carpeta segura</strong>: un espacio aparte, con su propio bloqueo, donde puedes guardar fotos, archivos y hasta apps. Puede usar un PIN o patrón distinto del de la pantalla, que es lo más valioso de esta opción.</p>

<h2>3. Una app de bóveda de terceros</h2>
<p>Hay muchas apps que esconden archivos. Antes de instalar una, revisa tres cosas: que cifre los archivos (no solo los renombre), que explique dónde se guardan y que no te pida permisos que no necesita.</p>

<h2>Si pasas de Android a iPhone</h2>
<p>Tus fotos ocultas no se mueven solas. Sácalas de la carpeta protegida antes de migrar, pásalas al iPhone y vuelve a protegerlas allí. En iPhone puedes usar el Álbum Oculto o una bóveda cifrada con una llave propia.</p>
<div class="call"><b>En iPhone: AryVault</b><p>Dibujas un patrón, importas tus fotos y videos y quedan cifrados en tu dispositivo. Sin cuentas y sin nube. AryVault es solo para iPhone y iPad.</p>%s</div>

<h2>Cuál elegir</h2>
<table class="cmp"><tr><th>Si quieres…</th><th>Usa</th></tr>
<tr><td>Esconder fotos de la galería, rápido</td><td>Carpeta bloqueada de Google Fotos</td></tr>
<tr><td>Una llave distinta de la de la pantalla</td><td>Carpeta segura de Samsung</td></tr>
<tr><td>Control total sobre el cifrado</td><td>Una bóveda que cifre y explique dónde guarda todo</td></tr></table>
""" % btn("sm","Ver AryVault en el App Store"),
[("¿Las fotos de la Carpeta bloqueada se respaldan en la nube?","Dependen de cómo la configures. Revisa en los ajustes de la carpeta si se guardan solo en el teléfono, porque si lo pierdes sin respaldo podrías perderlas."),
 ("¿Puedo pasar mi Carpeta segura a un iPhone?","No directamente. Hay que sacar los archivos de la carpeta, transferirlos al iPhone y protegerlos de nuevo allí.")])

guide("que-es-el-cifrado-aes-256",
"Qué es el cifrado AES-256 y por qué importa en una app de fotos privadas",
"AES-256 explicado sin tecnicismos: qué protege, por qué se considera muy seguro y por qué la llave (tu patrón o contraseña) es la parte que más importa.",
"Seguridad",4,
"Muchas apps dicen que usan AES-256. Esto es lo que significa, qué garantiza de verdad y dónde está el punto débil que casi nadie menciona.",
"""
<h2>Qué es AES-256</h2>
<p>AES es un estándar de cifrado que usan gobiernos, bancos y apps de mensajería. Convierte tus archivos en datos ilegibles mediante una <strong>llave</strong> de 256 bits. Sin esa llave, el archivo es ruido.</p>
<p>No se conoce una forma práctica de romper AES-256 probando llaves una por una: el número de combinaciones es astronómico. Por eso se considera muy seguro cuando está bien implementado.</p>

<h2>Lo importante: de dónde sale la llave</h2>
<p>El cifrado es tan fuerte como la forma en que se obtiene la llave. En una app para personas, la llave se <em>deriva</em> de algo que tú recuerdas: un patrón, un PIN o una contraseña. Ese dato es mucho más corto que 256 bits, así que es el verdadero eslabón débil.</p>
<p>Para compensarlo se usa una función de derivación (por ejemplo PBKDF2) que repite el cálculo cientos de miles de veces. Así, cada intento de adivinar tu patrón cuesta mucho más tiempo a un atacante.</p>

<h2>Qué conviene exigirle a una app</h2>
<ul>
<li>Que cifre los archivos, no solo los esconda o los renombre.</li>
<li>Que derive la llave de algo tuyo, sin una copia en un servidor.</li>
<li>Que use un modo moderno como AES-GCM, que además detecta si alguien altera el archivo.</li>
<li>Que sea clara sobre qué pasa si olvidas la llave.</li>
</ul>
<div class="call"><b>Así lo hace AryVault</b><p>Cifra con AES-256-GCM y deriva la llave de tu patrón con PBKDF2 y 200.000 vueltas. Todo ocurre en tu dispositivo, sin cuentas ni servidores. Por eso, sin tu patrón o tu código de recuperación, nadie puede abrir la bóveda, ni nosotros.</p>%s</div>

<h2>Lo que el cifrado no resuelve</h2>
<p>Si alguien ve tu pantalla mientras dibujas el patrón, o si guardas las mismas fotos en otro lugar sin proteger, el cifrado no ayuda. Es una pieza de la seguridad, no toda.</p>
""" % btn("sm","Descargar AryVault"),
[("¿AES-256 se puede romper?","No se conoce un método práctico para romper AES-256 probando todas las llaves. Los ataques reales suelen apuntar a la contraseña o al patrón, no al algoritmo."),
 ("¿Qué pasa si olvido mi patrón?","Si el cifrado se hace en tu dispositivo, nadie puede recuperarlo por ti. En AryVault necesitas el código de recuperación que se muestra al crear la bóveda.")])

guide("como-ocultar-documentos-en-iphone",
"Cómo guardar documentos privados en iPhone: pasaporte, contratos y más",
"Guarda de forma privada tu pasaporte, contratos o recetas en iPhone. Compara la app Archivos, las notas bloqueadas y una bóveda cifrada.",
"Documentos",5,
"Un pasaporte, un contrato o una receta no deberían estar sueltos en la galería ni en una carpeta cualquiera. Estas son las formas de guardarlos en iPhone y cuándo usar cada una.",
"""
<h2>1. La app Archivos</h2>
<p>Es cómoda para ordenar documentos, pero <strong>no tiene un bloqueo propio por carpeta</strong>. Quien abra tu iPhone desbloqueado puede verlos. Sirve para documentos que no son sensibles.</p>

<h2>2. Notas bloqueadas</h2>
<p>En la app Notas puedes escanear un documento, guardarlo en una nota y bloquearla con contraseña o Face ID. Funciona bien para unos pocos documentos y es nativa de Apple.</p>
<ol>
<li>Crea una nota y toca el botón de la cámara para <strong>Escanear documentos</strong>.</li>
<li>Toca los tres puntos y elige <strong>Bloquear</strong>.</li>
<li>Define la contraseña o usa Face ID.</li>
</ol>

<h2>3. Una bóveda cifrada</h2>
<p>Una bóveda guarda PDF, imágenes y otros archivos cifrados dentro de la app, con una llave que tú eliges. Es la opción más cómoda cuando son muchos documentos o cuando quieres una llave distinta de la del teléfono.</p>
<div class="call"><b>Con AryVault</b><p>La sección <strong>Documentos</strong> guarda PDF y archivos cifrados, y puedes escanear con la cámara desde el botón +. Sin cuentas ni nube.</p>%s</div>

<h2>Buenas prácticas con documentos de identidad</h2>
<ul>
<li>Guarda solo lo necesario y bórralo cuando ya no haga falta.</li>
<li>No envíes copias por chat si puedes evitarlo: quedan en el historial de otra persona.</li>
<li>Si compartes una copia, anota para qué es o márcala con esa finalidad.</li>
<li>Elimina el original de Fotos y vacía <strong>Eliminados recientemente</strong>.</li>
</ul>
""" % btn("sm","Probar AryVault"),
[("¿Es seguro guardar mi pasaporte en el teléfono?","Es más seguro si el archivo está cifrado y con una llave propia. Evita dejarlo suelto en la galería o en chats."),
 ("¿Puedo guardar PDF en AryVault?","Sí. La sección Documentos admite PDF y otros archivos, y también permite escanear con la cámara.")])

guide("como-proteger-fotos-de-tus-hijos",
"Cómo proteger las fotos de tus hijos en el teléfono",
"Consejos prácticos para cuidar las fotos de tus hijos: qué compartir, qué guardar en privado y cómo evitar que se filtren por descuido.",
"Familia",5,
"Las fotos de los niños son de lo más valioso que hay en un teléfono. Estas son medidas simples para cuidarlas sin dejar de disfrutarlas.",
"""
<h2>1. Piensa antes de compartir</h2>
<ul>
<li>Pregúntate si esa foto la dejarías en un lugar público y para siempre.</li>
<li>Evita fotos con uniforme escolar, nombre completo o la fachada de tu casa.</li>
<li>Si publicas, usa listas cerradas de familiares y no perfiles abiertos.</li>
</ul>

<h2>2. Revisa los datos que viajan con la foto</h2>
<p>Las fotos pueden llevar la ubicación donde se tomaron. En iPhone, al compartir, toca <strong>Opciones</strong> y desactiva <strong>Ubicación</strong> para que no se envíe esa información.</p>

<h2>3. Guarda las más privadas en un lugar protegido</h2>
<p>Las fotos de bebés, de baño, de salud o las que no quieres que vea cualquiera que tome tu teléfono merecen una llave aparte. La galería se abre con el código del teléfono, y a menudo los niños lo conocen o lo ven.</p>
<div class="call"><b>Con AryVault</b><p>Importas esas fotos con tu patrón y quedan cifradas en tu iPhone. Puedes tener varias bóvedas, cada una con su propio patrón, con AryVault Pro.</p>%s</div>

<h2>4. Cuida quién usa tu teléfono</h2>
<ul>
<li>Cambia tu código si un niño lo conoce.</li>
<li>Activa el Tiempo en pantalla para limitar compras y apps.</li>
<li>Enséñales a no aceptar fotos o mensajes de desconocidos.</li>
</ul>

<h2>5. Haz respaldo de lo que más quieres</h2>
<p>Perder fotos de la infancia duele. Guarda una copia cifrada o un respaldo de iCloud, y comprueba de vez en cuando que se abre.</p>
""" % btn("sm","Descargar AryVault"),
[("¿Es seguro subir fotos de mis hijos a redes sociales?","Depende de la configuración y de a quién se las muestres. Lo más prudente es usar listas cerradas y evitar datos que identifiquen al niño o su casa."),
 ("¿Cómo quito la ubicación de una foto antes de enviarla?","En iPhone, al compartir toca Opciones y desactiva Ubicación. Así no se incluye ese dato en el envío.")])

guide("que-pasa-con-tus-fotos-si-pierdes-el-iphone",
"Qué pasa con tus fotos si pierdes el iPhone y cómo prepararte",
"Si pierdes tu iPhone, tus fotos pueden quedar expuestas o perderse. Qué hacer en ese momento y cómo prepararte con anticipación.",
"Seguridad",5,
"Perder el iPhone da miedo por lo que tiene dentro. Con unos pasos hechos a tiempo, tus fotos no se pierden y no quedan al alcance de quien lo encuentre.",
"""
<h2>Antes de perderlo: prepárate</h2>
<ol>
<li>Activa <strong>Buscar mi iPhone</strong> en Ajustes → tu nombre → Buscar.</li>
<li>Usa un código largo en lugar de uno de cuatro dígitos.</li>
<li>Haz respaldo de tus fotos y archivos importantes.</li>
<li>Protege lo más privado con una llave distinta de la del teléfono.</li>
</ol>

<h2>Si ya lo perdiste</h2>
<ol>
<li>Entra a <strong>icloud.com/find</strong> o usa otro dispositivo Apple.</li>
<li>Activa el <strong>Modo Perdido</strong>: bloquea el equipo y muestra un mensaje con tu contacto.</li>
<li>Si crees que no volverá, usa <strong>Borrar este iPhone</strong>.</li>
<li>Avisa a tu operador para suspender la línea y cambia contraseñas importantes.</li>
</ol>

<h2>Qué puede ver quien lo encuentre</h2>
<p>Con el teléfono bloqueado y un código sólido, el acceso es difícil. Pero si lo encuentran desbloqueado, o si conocen tu código, la galería queda abierta. Una bóveda con llave propia añade una segunda barrera.</p>
<div class="call"><b>Una segunda llave con AryVault</b><p>Tus fotos y videos importantes quedan cifrados con tu patrón. Además, la app se bloquea sola tras un rato sin uso. Sin cuentas ni nube.</p>%s</div>

<h2>No pierdas tus fotos, además de protegerlas</h2>
<p>Proteger no es lo mismo que respaldar. Si pierdes el iPhone y no hay copia, las fotos se van con él. En AryVault puedes exportar un respaldo cifrado y guardarlo en iCloud Drive: sigue protegido con tu patrón.</p>
""" % btn("sm","Descargar AryVault"),
[("¿Puedo recuperar mis fotos si pierdo el iPhone?","Solo si tenías un respaldo. iCloud Fotos o un respaldo cifrado guardado aparte permiten restaurarlas en otro dispositivo."),
 ("¿Borrar el iPhone a distancia elimina las fotos del teléfono perdido?","Sí, el borrado remoto elimina los datos del equipo la próxima vez que se conecte a internet. Por eso conviene tener respaldo antes.")])

MODE='<button class="mode" type="button" aria-label="Cambiar entre modo claro y oscuro"><svg class="moon" viewBox="0 0 24 24"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>'
NAV='''<nav class="top"><div class="wrap">
 <a class="brand" href="../"><img src="../img/icon.png" alt="">AryVault</a>
 <ul><li><a href="../#preocupaciones">Por qué</a></li><li><a href="../#prueba">Pruébalo</a></li><li><a href="../#funciones">Funciones</a></li><li><a href="./">Guías</a></li><li><a href="../#soporte">Soporte</a></li></ul>
 <div class="nr"><a class="btn sm" href="APPURL">LOGOSVG Descargar</a>MODEBTN</div>
</div></nav>'''.replace('APPURL',APP).replace('LOGOSVG',LOGO).replace('MODEBTN',MODE)
FOOT='''<footer><div class="wrap">
 <span>© 2026 AryVault · Brayan A. Heyliger</span>
 <span><a href="../">Inicio</a> &nbsp;·&nbsp; <a href="./">Guías</a> &nbsp;·&nbsp; <a href="../privacy.html">Política de privacidad</a> &nbsp;·&nbsp; <a href="mailto:heyligermedia@gmail.com">Contacto</a></span>
</div></footer>'''
HEAD='''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%(t)s · AryVault</title>
<meta name="description" content="%(d)s">
<link rel="canonical" href="%(u)s">
<meta name="apple-itunes-app" content="app-id=6843023457">
<meta property="og:type" content="article"><meta property="og:title" content="%(t)s"><meta property="og:description" content="%(d)s"><meta property="og:url" content="%(u)s"><meta property="og:image" content="'''+BASE+'''img/lobby.jpg">
<link rel="icon" href="../img/icon.png"><link rel="apple-touch-icon" href="../img/icon.png">
<script>var t="dark";try{t=localStorage.getItem("av")||"dark"}catch(e){}document.documentElement.dataset.theme=t</script>
<link rel="stylesheet" href="../assets/site.css?v=6">
<noscript><style>.rv{opacity:1!important;transform:none!important}</style></noscript>
%(ld)s
</head><body><div id="bar"></div>
'''
CTA='''<div class="art" style="padding-top:0"><div class="cta-end rv z">
 <div class="mini"><div class="pad" id="finalpad"></div></div>
 <h2>La solución: AryVault</h2>
 <p>Dibuja tu patrón y guarda tus fotos, videos, notas y contraseñas cifrados. Sin nube y sin cuentas.</p>
 <a class="btn lg wh pulse" href="%s">%sDescargar en el App Store</a>
</div></div>'''%(APP,LOGO)

def ld(g):
    a={"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"inLanguage":"es","datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":BASE+"guias/%s.html"%g["slug"],"author":{"@type":"Person","name":"Brayan A. Heyliger"},"publisher":{"@type":"Organization","name":"AryVault","logo":{"@type":"ImageObject","url":BASE+"img/icon.png"}},"image":BASE+"img/lobby.jpg"}
    out='<script type="application/ld+json">%s</script>'%json.dumps(a,ensure_ascii=False)
    if g["faq"]:
        f={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in g["faq"]]}
        out+='<script type="application/ld+json">%s</script>'%json.dumps(f,ensure_ascii=False)
    return out

ENMAP={"como-ocultar-fotos-en-iphone":"how-to-hide-photos-on-iphone","que-es-el-cifrado-aes-256":"what-is-aes-256-encryption","que-pasa-con-tus-fotos-si-pierdes-el-iphone":"what-happens-to-your-photos-if-you-lose-your-iphone"}
for g in G:
    rel="".join('<a href="%s.html">%s</a>'%(o["slug"],o["title"]) for o in G if o is not g)[:0]
    others=[o for o in G if o is not g][:3]
    rel="".join('<a href="%s.html">%s</a>'%(o["slug"],o["title"]) for o in others)
    faq=""
    if g["faq"]:
        faq="<h2>Preguntas frecuentes</h2>"+"".join("<details><summary>%s</summary><p>%s</p></details>"%(q,r) for q,r in g["faq"])
    html=HEAD%dict(t=g["title"],d=g["desc"],u=BASE+"guias/%s.html"%g["slug"],ld=ld(g))
    if g["slug"] in ENMAP:
        html=html.replace('<meta name="apple-itunes-app"','<link rel="alternate" hreflang="es" href="%s"><link rel="alternate" hreflang="en" href="%sen/guides/%s.html"><meta name="apple-itunes-app"'%(BASE+"guias/%s.html"%g["slug"],BASE,ENMAP[g["slug"]]),1)
    html+=NAV+'''
<article class="art">
 <div class="crumb"><a href="../">Inicio</a> › <a href="./">Guías</a></div>
 <div class="meta"><span>%s</span><span style="background:none;color:var(--mu);padding:5px 0">%d min de lectura · Actualizado el 7 dic 2026</span></div>
 <h1>%s</h1>
 <p class="intro">%s</p>
 %s
 %s
</article>
%s
<aside class="rel"><h3>Te puede interesar</h3>%s</aside>
%s
<script src="../assets/site.js?v=6"></script></body></html>'''%(g["tag"],g["mins"],g["title"],g["intro"],g["body"],faq,CTA,rel,FOOT)
    open(os.path.join(ROOT,"guias",g["slug"]+".html"),"w",encoding="utf-8").write(html)

# hub
cards="".join('<a class="gc rv" style="--d:%d" href="%s.html"><span class="tag">%s · %d min</span><h3>%s</h3><p>%s</p><span class="more">Leer guía</span></a>'%(i%3,g["slug"],g["tag"],g["mins"],g["title"],g["desc"]) for i,g in enumerate(G))
hub=HEAD%dict(t="Guías de privacidad para iPhone: fotos, videos y contraseñas",d="Guías claras para ocultar fotos y videos en iPhone, proteger tu privacidad y elegir una bóveda cifrada segura.",u=BASE+"guias/",ld="")
hub+=NAV+'''
<main class="hub"><div class="wrap">
 <div class="center"><span class="pill">Guías</span><h1 style="margin-top:18px;font-size:clamp(34px,5vw,56px)">Guías para <span class="grad">proteger tu privacidad</span></h1><p class="sub">Respuestas simples a lo que más se pregunta sobre fotos privadas, bóvedas y seguridad en iPhone.</p></div>
 <div class="gcards">%s</div>
</div></main>
<div class="art" style="max-width:1120px;padding-bottom:70px"><div class="cta-end rv z"><div class="mini"><div class="pad" id="finalpad"></div></div><h2>La solución: AryVault</h2><p>Una bóveda con tu patrón, cifrada y sin cuentas. Para iPhone y iPad.</p><a class="btn lg wh pulse" href="%s">%sDescargar en el App Store</a></div></div>
%s
<script src="../assets/site.js?v=6"></script></body></html>'''%(cards,APP,LOGO,FOOT)
open(os.path.join(ROOT,"guias","index.html"),"w",encoding="utf-8").write(hub)

urls=[BASE,BASE+"guias/"]+[BASE+"guias/%s.html"%g["slug"] for g in G]+[BASE+"privacy.html"]
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>\n"%(u,DATE) for u in urls)+'</urlset>\n')
open(os.path.join(ROOT,"robots.txt"),"w").write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n"%BASE)
print("ok",len(G))
