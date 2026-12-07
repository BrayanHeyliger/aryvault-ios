import json,sys,glob,os
files=sorted(glob.glob(os.path.expanduser('~/Library/Logs/DiagnosticReports/App-*.ips')))[-2:]
for f in files:
    print("=====",os.path.basename(f))
    try:
        raw=open(f,errors='replace').read()
        head,_,body=raw.partition("\n")
        try:r=json.loads(body)
        except Exception:r=json.loads(raw)
        print("exception:",json.dumps(r.get("exception")))
        print("termination:",json.dumps(r.get("termination")))
        print("asi:",json.dumps(r.get("asi"))[:600])
        print("lastExceptionBacktrace:")
        imgs=r.get("usedImages",[])
        def nm(fr):
            i=fr.get("imageIndex");n=imgs[i].get("name","?") if i is not None and i<len(imgs) else "?"
            return f'{n} {fr.get("symbol","")} +{fr.get("symbolLocation",fr.get("imageOffset",""))}'
        for fr in (r.get("lastExceptionBacktrace") or [])[:14]:print("  ",nm(fr))
        for t in r.get("threads",[]):
            if t.get("triggered"):
                print("hilo que fallo:",t.get("name",""),t.get("queue",""))
                for fr in t.get("frames",[])[:18]:print("  ",nm(fr))
    except Exception as e:
        print("no se pudo leer:",e);print(open(f,errors='replace').read()[:1500])
