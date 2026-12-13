import json,subprocess,time,random,sys,re
S='/private/tmp/claude-501/s/669174856825/scratchpad/'
def ficha(pid):
    url='https://business.facebook.com/latest/insights/object_insights/?content_id=%s&business_id=145570964330732&asset_id=112343994446588'%pid
    subprocess.run(['osascript','-e','tell application "Google Chrome" to set URL of active tab of (first window whose URL of active tab contains "business.facebook.com") to "%s"'%url],capture_output=True)
    time.sleep(13+random.random()*5)
    for intento in range(3):
        t=subprocess.run([S+'ax'],capture_output=True,text=True).stdout
        if 'Ingresos' in t or 'Visualizaciones' in t: break
        time.sleep(6)
    open(S+'ficha_%s.txt'%pid,'w').write(t)
    L=[]; f=False
    for ln in t.split('\n'):
        p=ln.split('\t')
        if p[0]=='AXWebArea' and 'Meta Business' in ln: f=True; continue
        if 'Claude for Chrome' in ln: f=False
        if f and len(p)>1 and p[1].strip() and p[1].strip()!='​': L.append(p[1].strip())
    def tras(etq,n=1,desde=0):
        for i in range(desde,len(L)):
            if L[i]==etq:
                return L[i+n] if i+n<len(L) else None
        return None
    d={'post_id':pid}
    d['titulo']=L[2] if len(L)>2 else None
    try:
        i=L.index('Seguidores'); d['vistas'],d['espectadores'],d['interacciones'],d['tiempo']=L[i+1:i+5]
    except Exception: pass
    d['prom']=tras('Tiempo promedio de reproducción')
    try:
        i=L.index('Ingresos totales'); d['ingresos']=L[i+1]; d['estado']=L[i+2]; d['estado2']=L[i+3]
    except Exception:
        j=[k for k,x in enumerate(L) if 'Ingresos aproximados' in x]
        d['ingresos_ctx']=L[j[0]:j[0]+8] if j else 'SIN SECCION DE INGRESOS'
    avisos=[x for x in L if re.search(r'verific|contraseña|inicia sesión|restring|limitad|no es apto|no cumple|infracci|original|reutiliz|elegib',x,re.I)]
    d['avisos']=avisos[:6]
    return d
ids=json.loads(sys.argv[1]); res=[]
for nombre,pid in ids:
    d=ficha(pid); d['nombre']=nombre; res.append(d); print(json.dumps(d,ensure_ascii=False),flush=True)
    if any(re.search(r'verific|contraseña|inicia sesión',a,re.I) for a in d.get('avisos',[])): print('ALTO: pide verificación'); break
    time.sleep(3+random.random()*4)
json.dump(res,open(S+sys.argv[2],'w'),ensure_ascii=False,indent=1)
