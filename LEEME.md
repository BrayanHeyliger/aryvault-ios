# AryVault para iPhone (paso 1: envoltorio)

Este proyecto envuelve la web de AryVault (carpeta `www/`) con Capacitor y la compila en la nube con Codemagic, sin necesitar Mac.

## Lo que haces tú (una sola vez)
1. En App Store Connect > Usuarios y acceso > Integraciones: crea una **clave de API** (rol App Manager) y descarga el `.p8`.
2. Crea la app en App Store Connect con el identificador `com.aryvault.app` (puedes cambiarlo, pero igual en `capacitor.config.json` y `codemagic.yaml`).
3. En codemagic.io: inicia sesión con GitHub, sube este proyecto a un repositorio, agrégalo y en Teams > Integraciones añade la clave con el nombre `AryVault-API`.
4. Lanza el flujo `ios-testflight`. Si todo sale bien, llega una compilación a TestFlight para probar en tu iPhone.

## Pendiente antes de enviar a revisión
- Guardar los archivos cifrados en almacenamiento nativo (hoy usan IndexedDB, que iOS puede borrar).
- Face ID y cámara nativos, para que Apple no lo trate como una simple web.
- Compra integrada (StoreKit) para Pro y de por vida.
- Política de privacidad, capturas y ficha de la tienda.
