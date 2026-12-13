#!/bin/bash
# Prueba del menú nuevo y de la guía para usuarios nuevos en simuladores (iPhone pequeño, iPhone grande, iPad).
# Uso: bash scripts/menu_test/run.sh <carpeta_resultado>
OUT="$1"; mkdir -p "$OUT/capturas"
HERE="$(cd "$(dirname "$0")" && pwd)"; BID="com.aryvault.app"
build(){ (cd ios/App && xcodebuild -workspace App.xcworkspace -scheme App -configuration Release \
  -sdk iphonesimulator -destination 'generic/platform=iOS Simulator' \
  -derivedDataPath "$CM_BUILD_DIR/$1" CODE_SIGNING_ALLOWED=NO build 2>&1 | tail -15) }
# 1) App tal cual (para ver la guía en una instalación nueva)
build ddA; A="$CM_BUILD_DIR/ddA/Build/Products/Release-iphonesimulator/App.app"; test -d "$A" || exit 1
# 2) App con bóveda de ejemplo (para ver el menú)
PUB=ios/App/App/public
cp "$HERE/demo.js" "$PUB/demo.js"
python3 - "$PUB/index.html" <<'PY'
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
s=s.replace("<head>","<head><script>try{localStorage.setItem('av_tour','1');localStorage.setItem('av_tour2','1')}catch(e){}</script>",1)
i=s.rindex("</body>");s=s[:i]+'<script src="demo.js"></script>'+s[i:]
open(p,"w",encoding="utf-8").write(s);print("pagina de ejemplo lista")
PY
build ddB; B="$CM_BUILD_DIR/ddB/Build/Products/Release-iphonesimulator/App.app"; test -d "$B" || exit 1
# 3) Equipos
xcrun simctl list devices available -j > "$OUT/devices.json"
PICK=$(python3 - "$OUT/devices.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1]))["devices"]
ios=[(k,v) for k,v in d.items() if "iOS" in k]
ios.sort(key=lambda kv:[int(x) for x in kv[0].split("iOS-")[-1].split("-") if x.isdigit()],reverse=True)
devs=[x for k,v in ios for x in v]
def find(*alts):
    for keys in alts:
        for x in devs:
            if all(k.lower() in x["name"].lower() for k in keys): return x
want=[("1_iphone_grande",(("iPhone","Pro Max"),("iPhone","Plus"))),
      ("2_iphone_pequeno",(("iPhone","SE"),("iPhone","16e"),("iPhone","17e"),("iPhone","mini"))),
      ("3_ipad",(("iPad","Air"),("iPad","Pro"),("iPad",)))]
for tag,alts in want:
    x=find(*alts)
    if x: print(tag+"|"+x["udid"]+"|"+x["name"])
PY
)
echo "$PICK"
while IFS='|' read -r TAG UDID NAME; do
  [ -z "$UDID" ] && continue
  echo "=============== $NAME ($TAG) ==============="; D="$OUT/capturas/$TAG"; mkdir -p "$D"; echo "$NAME" > "$D/nombre.txt"
  xcrun simctl boot "$UDID" 2>/dev/null; xcrun simctl bootstatus "$UDID" -b >/dev/null 2>&1; sleep 4
  xcrun simctl install "$UDID" "$A" && xcrun simctl launch "$UDID" "$BID"
  sleep 8; xcrun simctl io "$UDID" screenshot "$D/1_guia.png"
  xcrun simctl terminate "$UDID" "$BID"; xcrun simctl uninstall "$UDID" "$BID"
  xcrun simctl install "$UDID" "$B" && xcrun simctl launch "$UDID" "$BID"
  sleep 7; xcrun simctl io "$UDID" screenshot "$D/2_menu_arriba.png"
  sleep 9; xcrun simctl io "$UDID" screenshot "$D/3_menu_abajo.png"
  ls -la "$D"; xcrun simctl shutdown "$UDID" 2>/dev/null
done <<< "$PICK"
pip3 install --quiet pillow 2>&1 | tail -2
python3 "$HERE/hoja.py" "$OUT" && ls -la "$OUT/menu_y_guia.png"
exit 0
