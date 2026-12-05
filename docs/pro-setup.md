# Cobro Pro: pasos para activarlo

El código ya está listo. Falta crear los productos y pegar la clave.

## 1. App Store Connect
1. Acuerdos, impuestos y banca: aceptar "Apps de pago" y llenar banco e impuestos.
2. Programa para pequeñas empresas: inscribirse (comisión 15 %).
3. La app, Monetización, Suscripciones: crear un grupo "AryVault Pro" con dos productos:
   - `aryvault_pro_monthly` (mensual, 7 días de prueba gratis)
   - `aryvault_pro_yearly` (anual, 7 días de prueba gratis)
4. La app, Compras dentro de la app: crear `aryvault_pro_lifetime` (no consumible, pago único).
5. Cada producto necesita nombre, descripción y captura para revisión.

## 2. RevenueCat (revenuecat.com)
1. Crear proyecto y app iOS con el bundle `com.aryvault.app`.
2. Subir la clave de compras (Shared Secret o clave App Store Connect API).
3. Products: importar los 3 productos.
4. Entitlements: crear uno llamado exactamente `pro` y unir los 3 productos.
5. Offerings: oferta `default` con 3 paquetes: Monthly, Annual y Lifetime.
6. Copiar la clave pública de iOS (empieza con `appl_`).

## 3. En el código
En `www/index.html` cambiar `RC_KEY='appl_REEMPLAZAR_CON_TU_CLAVE'` por la clave real
(y lo mismo en la copia web). Sin esto el botón dice "Las compras estarán disponibles muy pronto".

## 4. Probar
Crear un usuario Sandbox en App Store Connect (Usuarios y acceso, Sandbox) y comprar desde TestFlight.
