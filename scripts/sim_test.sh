#!/bin/bash
# Abre la app compilada en simuladores de iPad e iPhone, comprueba que sigue viva y guarda capturas y registros de cierres.
APP="$1"; OUT="$2"; BID="com.aryvault.app"
mkdir -p "$OUT"
xcrun simctl list devices available -j > "$OUT/devices.json"
# Elige iPads (13", mini, uno cualquiera) y iPhones (el mas grande y uno chico)
PICK=$(python3 - "$OUT/devices.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1]))["devices"]
ios=[(k,v) for k,v in d.items() if "iOS" in k]
ios.sort(key=lambda kv:[int(x) for x in kv[0].split("iOS-")[-1].split("-") if x.isdigit()],reverse=True)
devs=[x for k,v in ios for x in v]
def find(*keys):
    for x in devs:
        if all(k.lower() in x["name"].lower() for k in keys): return x
want=[("ipad_13",("iPad","13")),("ipad_mini",("iPad","mini")),("ipad_air",("iPad","Air")),("iphone_pro_max",("iPhone","Pro Max")),("iphone_se",("iPhone","SE"))]
seen=set()
for tag,keys in want:
    x=find(*keys)
    if x and x["udid"] not in seen:
        seen.add(x["udid"]);print(tag+"|"+x["udid"]+"|"+x["name"])
PY
)
echo "$PICK"
FAIL=0
while IFS='|' read -r TAG UDID NAME; do
  [ -z "$UDID" ] && continue
  echo "=============== $NAME ($TAG) ==============="
  xcrun simctl boot "$UDID" 2>/dev/null; xcrun simctl bootstatus "$UDID" -b >/dev/null 2>&1
  xcrun simctl install "$UDID" "$APP" || { echo "NO SE PUDO INSTALAR en $NAME"; FAIL=1; continue; }
  xcrun simctl launch --terminate-running-process --stdout="$OUT/$TAG.stdout.txt" --stderr="$OUT/$TAG.stderr.txt" "$UDID" "$BID" > "$OUT/$TAG.launch.txt" 2>&1; cat "$OUT/$TAG.launch.txt"
  sleep 4; xcrun simctl io "$UDID" screenshot "$OUT/${TAG}_1_intro.png" >/dev/null 2>&1
  sleep 12; xcrun simctl io "$UDID" screenshot "$OUT/${TAG}_2_despues.png" >/dev/null 2>&1
  if xcrun simctl spawn "$UDID" launchctl list | grep -q "UIKitApplication:$BID"; then
    PIDCOL=$(xcrun simctl spawn "$UDID" launchctl list | grep "UIKitApplication:$BID" | awk '{print $1}')
    if [ "$PIDCOL" = "-" ]; then echo ">>> $NAME: LA APP SE CERRO"; FAIL=1; else echo ">>> $NAME: la app sigue abierta (pid $PIDCOL)"; fi
  else echo ">>> $NAME: LA APP SE CERRO"; FAIL=1; fi
  xcrun simctl spawn "$UDID" log show --last 2m --predicate 'process == "App"' --style compact 2>/dev/null > "$OUT/$TAG.full.txt"
  tail -60 "$OUT/$TAG.full.txt" > "$OUT/$TAG.log.txt"
  echo "--- salida de la app ($NAME) ---"; cat "$OUT/$TAG.stdout.txt" "$OUT/$TAG.stderr.txt" 2>/dev/null | cut -c1-420 | head -40
  echo "--- mensajes de la app ($NAME) ---"; grep -a -E "DBG|⚡️|\[error\]|Terminat|didFail|WebContent.*(crash|terminat)" "$OUT/$TAG.full.txt" | cut -c1-420 | head -40
  xcrun simctl shutdown "$UDID" 2>/dev/null
done <<< "$PICK"
# Registros de cierres del Mac
mkdir -p "$OUT/crashes"; cp ~/Library/Logs/DiagnosticReports/*App* "$OUT/crashes/" 2>/dev/null
ls "$OUT/crashes" | head
python3 "$(dirname "$0")/crash_summary.py"
exit $FAIL
