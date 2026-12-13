#!/bin/bash
# Prueba de la ventana del nombre en simuladores (iPhone pequeño, iPhone grande, iPad) con el teclado real.
# Uso: bash scripts/ventana_test/run.sh <carpeta_resultado>
OUT="$1"; mkdir -p "$OUT/capturas" "$OUT/videos"
HERE="$(cd "$(dirname "$0")" && pwd)"
set -x
# 1) Pagina de prueba: botones "Probar antes" y "Probar despues", sin la guia inicial
PUB=ios/App/App/public
cp "$HERE/simtest.js" "$PUB/simtest.js"
python3 - "$PUB/index.html" <<'PY'
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
s=s.replace("<head>","<head><script>try{localStorage.setItem('av_tour','1')}catch(e){}</script>",1)
i=s.rindex("</body>");s=s[:i]+'<script src="simtest.js"></script>'+s[i:]
open(p,"w",encoding="utf-8").write(s);print("pagina de prueba lista")
PY
# 2) Objetivo de pruebas de interfaz
mkdir -p ios/App/AppUITests && cp "$HERE/VentanaNombreUITests.swift" ios/App/AppUITests/
ruby -e "require 'xcodeproj'" 2>/dev/null || gem install xcodeproj --user-install
ruby "$HERE/add_uitest.rb" || exit 1
# 3) Teclado en pantalla (no el del Mac)
defaults write com.apple.iphonesimulator ConnectHardwareKeyboard -bool false
# 4) Compilar
cd ios/App
xcodebuild build-for-testing -workspace App.xcworkspace -scheme AppUITest -configuration Debug \
  -destination 'generic/platform=iOS Simulator' -derivedDataPath "$CM_BUILD_DIR/ddt" 2>&1 | tail -40
if ! ls "$CM_BUILD_DIR"/ddt/Build/Products/*.xctestrun >/dev/null 2>&1; then
  echo "Reintento sin firma"
  xcodebuild build-for-testing -workspace App.xcworkspace -scheme AppUITest -configuration Debug \
    -destination 'generic/platform=iOS Simulator' -derivedDataPath "$CM_BUILD_DIR/ddt" CODE_SIGNING_ALLOWED=NO 2>&1 | tail -40
fi
cd - >/dev/null
XR=$(ls "$CM_BUILD_DIR"/ddt/Build/Products/*.xctestrun | head -1); echo "xctestrun: $XR"
[ -n "$XR" ] || exit 1
# 5) Elegir equipos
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
want=[("1_iphone_pequeno",(("iPhone","SE"),("iPhone","16e"),("iPhone","17e"),("iPhone","mini"))),
      ("2_iphone_grande",(("iPhone","Pro Max"),("iPhone","Plus"))),
      ("3_ipad",(("iPad","Air"),("iPad","Pro"),("iPad",)))]
for tag,alts in want:
    x=find(*alts)
    if x: print(tag+"|"+x["udid"]+"|"+x["name"])
PY
)
echo "$PICK"
while IFS='|' read -r TAG UDID NAME; do
  [ -z "$UDID" ] && continue
  echo "=============== $NAME ($TAG) ==============="
  xcrun simctl boot "$UDID" 2>/dev/null; xcrun simctl bootstatus "$UDID" -b >/dev/null 2>&1
  sleep 5
  xcrun simctl io "$UDID" recordVideo --codec h264 --force "$OUT/videos/$TAG.mp4" & RP=$!
  sleep 2
  rm -rf /tmp/avshots
  TEST_RUNNER_SHOTS_DIR="$OUT/capturas/$TAG" xcodebuild test-without-building -xctestrun "$XR" -destination "id=$UDID" \
    > "$OUT/$TAG.test.txt" 2>&1
  RC=$?; echo "resultado xcodebuild: $RC"
  if [ "$RC" != "0" ] && ! grep -q "MEDIDA" "$OUT/$TAG.test.txt"; then
    echo "reintento en $NAME"; sleep 10
    TEST_RUNNER_SHOTS_DIR="$OUT/capturas/$TAG" xcodebuild test-without-building -xctestrun "$XR" -destination "id=$UDID" \
      > "$OUT/$TAG.test.txt" 2>&1
    echo "resultado reintento: $?"
  fi
  if [ -d /tmp/avshots ] && [ -z "$(ls -A "$OUT/capturas/$TAG" 2>/dev/null)" ]; then mkdir -p "$OUT/capturas/$TAG"; cp /tmp/avshots/*.png "$OUT/capturas/$TAG/" 2>/dev/null; fi
  kill -INT $RP; wait $RP 2>/dev/null
  grep -E "MEDIDA|ABRIO|error:|failed|passed|Test Case" "$OUT/$TAG.test.txt" | head -40
  echo "NOMBRE $TAG = $NAME"
  ls "$OUT/capturas/$TAG" 2>/dev/null | head -30
  xcrun simctl shutdown "$UDID" 2>/dev/null
done <<< "$PICK"
# 6) Hoja de comparacion
pip3 install --quiet pillow 2>&1 | tail -2
python3 "$HERE/hoja.py" "$OUT" && ls -la "$OUT/comparacion.png"
grep -h -E "MEDIDA|ABRIO" "$OUT"/*.test.txt
set +x
python3 "$HERE/imprimir.py" "$OUT"
exit 0
