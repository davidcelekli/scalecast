import subprocess
F='src/scalecast/Forecaster.py'
def t():
    r=subprocess.run("python -m pytest -q -p no:cacheprovider test/test_auto_Xvar_select.py",shell=True,capture_output=True,text=True); return r.returncode,(r.stdout.strip().splitlines() or [''])[-1],r.stdout
b=t(); print('base',b[1]); 
if b[0]: print(b[2][-6000:]); raise SystemExit(1)
s=open(F).read()
for n,o,w in [('t name',"trend_metrics['t^' + str(i)]","trend_metrics['t' + str(i)]"),('lnt name',"trend_metrics['lnt^' + str(i)]","trend_metrics['lnt' + str(i)]"),('t powers',"['t^' + str(i) for i in range(2,pwr+1)]","['t^' + str(pwr) for i in range(2,pwr+1)]"),('lnt powers',"['lnt^' + str(i) for i in range(2,pwr+1)]","['lnt^' + str(pwr) for i in range(2,pwr+1)]")]:
    assert s.count(o)==1; open(F,'w').write(s.replace(o,w)); r=t(); open(F,'w').write(s); print('caught' if r[0] else 'MISS',n,r[1])
