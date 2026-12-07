# AryVault · Plan de versiones

## 1.0 (lanzamiento)
- Bóveda cifrada con patrón, Face ID, foto del intruso, modo coacción, bóvedas múltiples.
- AryVault Pro: mensual 2.99, anual 19.99, de por vida 29.99 (7 días gratis en suscripciones).
- Importar fotos con el selector de iOS (se puede abrir un álbum desde la pestaña Álbumes y seleccionar todo).

## 1.1 (siguiente)
1. **Alarma por intentos fallidos**: suena tras 2 patrones inválidos seguidos. Decidir: sirena fuerte o aviso discreto; cuándo se apaga (patrón correcto o a los pocos segundos). Probar con el iPhone en silencio (una app web puede no sonar).
2. **Importar un álbum completo con un botón**: lista de álbumes dentro de la app, botón "Importar álbum (N)" con barra de progreso. Requiere plugin nativo y permiso completo de fotos; revisar con cuidado el riesgo de rechazo de Apple.
3. **Frase de recuperación**: restaurar el respaldo cifrado de iCloud en un teléfono nuevo con una frase (ya existen guardar e importar respaldo).
4. **Modo claro en la app**: versión light con interruptor claro/oscuro. Revisar contraste en todas las pantallas, iPad incluido, y rehacer las capturas de la ficha en ambos modos.

## 1.2
- **Sincronizar iPhone y iPad** con iCloud, siempre cifrado. Cuidar conflictos (editar en dos aparatos) y probar mucho.

## 2.0
- **Compartir bóveda** con fecha de vencimiento, límite de aperturas y permiso de exportar. Necesita servidor o iCloud compartido para que los límites se cumplan de verdad.

## Reglas
- No anunciar en la ficha de la App Store funciones que aún no existen.
- Referencia de ideas: capturas de Vaultaire (compartir con límites, teléfono nuevo, iPhone y iPad).

## Ideas a futuro (sin fecha; nada se toca hasta que Apple apruebe 1.0)

**Cerca**
- Guardar desde otras apps (extensión "Guardar en AryVault" en Fotos, Safari, WhatsApp).
- Importar y borrar el original en un solo paso.
- Bloqueo automático por tiempo y ocultar la vista previa en el selector de apps.
- Generador de contraseñas y códigos 2FA.

**Medio plazo**
- Widget y Apple Watch para notas y contraseñas rápidas.
- Búsqueda de texto dentro de fotos y documentos escaneados.
- Contacto de emergencia con espera previa.
- Autodestrucción opcional tras X intentos fallidos.

**Largo plazo**
- Bóvedas compartidas (2.0), app para Mac e iPad con la misma bóveda.
- Bloqueo de apps específicas con la API de Tiempo en pantalla (Family Controls): requiere permiso aparte de Apple y el patrón no puede dibujarse encima de la otra app.
