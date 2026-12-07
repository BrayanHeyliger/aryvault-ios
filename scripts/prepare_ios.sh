#!/bin/bash
# Prepara el proyecto iOS igual que el flujo de TestFlight, pero sin firma (para simuladores).
npm install || exit 1
npm run build:native || exit 1
# El primer pod install falla a proposito (iOS minimo); se repite tras el parche, igual que el flujo de TestFlight
npx cap add ios || true
python3 - <<'PY'
import re
p = "ios/App/Podfile"
s = open(p).read()
s = re.sub(r"platform :ios, '[0-9.]+'", "platform :ios, '15.0'", s)
add = (
    "  installer.pods_project.targets.each do |t|\n"
    "    t.build_configurations.each do |c|\n"
    "      c.build_settings['CODE_SIGNING_ALLOWED'] = 'NO'\n"
    "      c.build_settings['CODE_SIGNING_REQUIRED'] = 'NO'\n"
    "      c.build_settings['IPHONEOS_DEPLOYMENT_TARGET'] = '15.0'\n"
    "    end\n"
    "  end\n"
)
new, n = re.subn(r"post_install do \|installer\|\n", lambda m: m.group(0) + add, s, count=1)
if n == 0:
    new = s + "\npost_install do |installer|\n" + add + "end\n"
open(p, "w").write(new)
PY
perl -pi -e 's/IPHONEOS_DEPLOYMENT_TARGET = [0-9.]+;/IPHONEOS_DEPLOYMENT_TARGET = 15.0;/g' ios/App/App.xcodeproj/project.pbxproj
npx cap sync ios || exit 1
SET=ios/App/App/Assets.xcassets/AppIcon.appiconset
cp resources/AppIcon-512@2x.png "$SET/AppIcon-512@2x.png"
PL=ios/App/App/Info.plist
/usr/libexec/PlistBuddy -c "Add :ITSAppUsesNonExemptEncryption bool false" $PL || true
add_key() { /usr/libexec/PlistBuddy -c "Delete :$1" $PL 2>/dev/null || true; /usr/libexec/PlistBuddy -c "Add :$1 string $2" $PL; }
add_key NSCameraUsageDescription "AryVault usa la camara para la foto del intruso y para tomar fotos y videos dentro de tu boveda."
add_key NSMicrophoneUsageDescription "AryVault usa el microfono para grabar notas de voz y videos dentro de tu boveda."
add_key NSPhotoLibraryUsageDescription "AryVault necesita acceso a tus fotos para importarlas a tu boveda cifrada."
add_key NSPhotoLibraryAddUsageDescription "AryVault puede guardar en tus fotos las imagenes que exportes de tu boveda."
add_key NSFaceIDUsageDescription "AryVault usa Face ID para abrir tu boveda sin dibujar el patron."
bash scripts/patch_scene.sh || exit 1
if [ "$DEBUG_OVERLAY" = "1" ]; then
python3 - <<'PY'
p="ios/App/App/public/index.html"
s=open(p,encoding="utf-8").read()
dbg='''<script>(function(){var d;function box(){if(!d){d=document.createElement("div");d.style.cssText="position:fixed;left:0;right:0;top:70px;z-index:2147483647;background:#b00020;color:#fff;font:13px/1.35 monospace;padding:8px;white-space:pre-wrap;word-break:break-all;max-height:60vh;overflow:hidden";(document.body||document.documentElement).appendChild(d)}return d}
function log(t){try{var b=box();b.textContent+=t.slice(0,400)+"\\n"}catch(e){}}
window.addEventListener("error",function(e){log("ERROR: "+e.message+" @"+(e.filename||"").split("/").pop()+":"+e.lineno)});
window.addEventListener("unhandledrejection",function(e){log("REJECT: "+(e.reason&&(e.reason.stack||e.reason.message||e.reason)))});
var ce=console.error;console.error=function(){try{log("console.error: "+[].slice.call(arguments).join(" "))}catch(x){}ce.apply(console,arguments)};
var n=0;var iv=setInterval(function(){n++;try{var ap=document.getElementById("app"),sp=document.getElementById("sp"),cs=sp?getComputedStyle(sp):null;console.log("DBG t="+n*2+"s rs="+document.readyState+" win="+innerWidth+"x"+innerHeight+" dpr="+devicePixelRatio+" vis="+document.visibilityState+" app="+(ap?ap.children.length:"none")+" sp="+(sp?(sp.className+" op="+cs.opacity+" r="+JSON.stringify(sp.getBoundingClientRect())):"no")+" body="+document.body.innerText.slice(0,40).replace(/\\n/g," "))}catch(e){console.log("DBG err "+e)}if(n>=10)clearInterval(iv)},2000);console.log("DBG js-inicio");
setTimeout(function(){var sp=document.getElementById("sp"),ap=document.getElementById("app");log("t=6s app="+(ap?ap.children.length:"none")+" sp="+!!sp+" body="+document.body.innerText.slice(0,60).replace(/\\n/g," "))},6000);
})()</script>'''
i=s.index("<head>")+6
open(p,"w",encoding="utf-8").write(s[:i]+dbg+s[i:])
print("overlay de depuracion agregado")
import json
cp="ios/App/App/capacitor.config.json"
c=json.load(open(cp));c["loggingBehavior"]="production";json.dump(c,open(cp,"w"),indent=2)
print("logs de JS activados")
PY
fi
