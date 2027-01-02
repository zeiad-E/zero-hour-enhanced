"""greenscene.py: test archives for the small power buildings: gr_s1 (whole, hurt, ruined in rows), gr_s2 (snow, night), grp_old (24 American power plants), grp_new (24 wind turbines), grp_sun (24 solar fields), for measuring; and the button pictures"""
import os, re, shutil, sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import pack, scene, w3d, testgreen as T, testpow; from PIL import Image; W=H+'/../perf/work/'; K='Data\\INI\\ObjectCreationList.ini'
def icons():
    """every button picture is the model itself on a dark blue or red ground"""
    S=Image.new('RGB',(256,256)); import subprocess
    J=[(w,subprocess.Popen([sys.executable,H+'/wfview.py',f'{W}green/icon_{w}.png','-35' if 'wind' in w else '-40','28' if 'wind' in w else '38','',''],env={**os.environ,'VIEW':f'green zhb_{w} '+('190' if 'wind' in w else '105')})) for w in T.WHAT]
    for i,(w,j) in enumerate(J):
        j.wait(); a=Image.open(f'{W}green/icon_{w}.png').convert('RGB'); bg=a.getpixel((2,2)); import numpy as np; p=np.asarray(a).astype(int); m=(abs(p-np.array(bg)).sum(2)>12); y,x=np.where(m); cx,cy=(x.min()+x.max())/2,(y.min()+y.max())/2; c=np.array((38,52,84) if T.WHAT[w][1]=='America' else (84,34,28)); g=np.linspace(1.5,.6,p.shape[0])[:,None,None]*c; q=np.where(m[...,None],p*1.15,g).clip(0,255).astype('u1'); im=Image.fromarray(q)
        if 'wind' in w: cy=y.min()+(y.max()-y.min())*.42
        for (X,Y,A,B) in ((i*62,0,60,48),((i%2)*124,50+(i//2)*100,122,98)):
            h=(y.max()-y.min())*(.86 if 'wind' in w else 1.12); v=max(h,(x.max()-x.min())*1.08*B/A); v=min(v,im.height); u=v*A/B; S.paste(im.crop((int(cx-u/2),int(cy-v/2),int(cx+u/2),int(cy+v/2))).resize((A,B),Image.LANCZOS),(X,Y))
    S.save(W+'green/icons.png'); S.save(W+'green/out/zhb_icons.tga')
def row(G,names,at): s=G[K].decode('latin1'); G[K]=(s[:s.index('ObjectCreationList OCL_Perf3')]+'ObjectCreationList OCL_Perf3\r\n'+''.join(f'  CreateObject\r\n    ObjectNames = {n}\r\n    Offset = X:{x} Y:{y} Z:0\r\n    Disposition = ON_GROUND_ALIGNED\r\n  End\r\n' for n,(x,y) in zip(names,at))+'End\r\n').encode('latin1'); return G
if __name__=='__main__':
    icons(); old=pack.read(W+'bl_old.big'); F=dict(old); F.update(T.greenfiles(F)); O='Data\\INI\\Object\\ZHBGreen.ini'; base=F[O].decode('latin1'); J=[]
    def copy(tag,f): return re.sub(r'(?m)^Object (\S+)',lambda m:f'Object {m[1]}{tag}',f(base))
    mod=lambda x:lambda s:re.sub(r'(?m)(ZHB_(?:US|CN)(?:WIND|SUN))(?:_[DENS]+)?\b',lambda m:m[1]+x,s)
    N=[v[0] for v in T.WHAT.values()]; at=[(scene.X0-30+(i%4)*62,scene.Y0-(i//4)*75) for i in range(12)]
    for t,V in (('gr_s1',(('',None),('_h',mod('_D')),('_r',mod('_E')))),('gr_s2',(('_s',mod('_S')),('_n',mod('_N')),('_x',mod('_ES'))))):
        G=dict(F); G[O]=(base+'\r\n'+'\r\n'.join(copy(x,f) for x,f in V if f)).encode('latin1'); J.append((t,row(G,[n+x for x,_ in V for n in N],at)))
    at=[(scene.X0-200+(i%6)*75,scene.Y0+100-(i//6)*95) for i in range(24)]; P={**old,**testpow.powfiles()}; J+=[('grp_old',row(P,['AmericaPowerPlant']*24,at)),('grp_wind',row(dict(F),[N[0],N[2]]*12,at)),('grp_sun',row(dict(F),[N[1],N[3]]*12,at))]
    for t,G in J: pack.write(W+t+'.big',G); shutil.copy(W+'bl_old.rep',W+t+'.rep')
    print('ok',len(F))
