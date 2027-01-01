"""ab.py <object name>[,notches]...: the same vehicles before and after, in the game"""
import re,subprocess,sys,os; from PIL import Image
import csv; T=os.environ.get('T','parade'); P=os.path.abspath('../perf'); V=[]; C=P+f'/work/pos_{T}.csv'; L={r['name']:(float(r['x']),float(r['y'])) for r in csv.DictReader(open(C if os.path.exists(C) else P+'/work/pa_old.csv')) if r['player']=='3'}
for a in sys.argv[1:]: n,_,z=a.partition(','); x,y=L[n]; V.append(f'{x},{y+5},{z or 0}')
env=dict(os.environ,TESTOPT=r'..\..\AppData\Local\Temp\zh-perf\opt\sh.ini',REC='1')
Q=[subprocess.Popen([sys.executable,'-u','look.py','work/v3/generalszh.exe',f'{T}_'+t,f'{T}_{t}.big','100','pa_'+t,*V],cwd=P,env=env,stdout=subprocess.PIPE,text=True) for t in ('old','new')]
for q in Q: o=q.communicate(timeout=100)[0]; print(*[l for l in o.splitlines() if 'CRASH' in l or 'Reason' in l or 'running' in l])
w,h=560,420; c=Image.new('RGB',(w*len(V),h*2))
for k in range(len(V)):
    for i,t in enumerate(('old','new')): im=Image.open(f'{P}/work/pa_{t}_{k}.png').convert('RGB'); c.paste(im.crop((508,200,788,410)).resize((w,h),Image.LANCZOS),(k*w,i*h))
c.save('work/ab.png')
