"""testall.py: every new building of all three sides in one archive, for the one test in the game and for playing.
-> ../perf/work/all_new.big; checks that no building overwrites the files of another and that nothing one of them changed in the data gets lost"""
import sys, os, re, time; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']
import pack, w3d, aiplace, testb, testbar, testwf, testair, china_testb, china_testwf, china_testbar, gla_testarm, gla_testsup, testpow, testsup, testgreen, china_testpow, china_testsup
W=H+'/../perf/work/'; BASE=H+'/../../play/ZHLooks-all-armies.big'
STEP=(('US command center',testb.files),('US barracks',testbar.barfiles),('US war factory',testwf.wffiles),('US airfield',testair.airfiles),('US power plant',testpow.powfiles),('US supply center',testsup.supfiles),('China command center',china_testb.chfiles),('China war factory',china_testwf.chwffiles),('China barracks',china_testbar.chbarfiles),('China power plant',china_testpow.chpowfiles),('China supply center',china_testsup.chsupfiles),('GLA, three buildings',gla_testarm.three),('GLA supply stash',gla_testsup.files),('wind and solar',testgreen.greenfiles))
GEO=r'(?m)^\s*(?:Geometry(?:Major|Minor)Radius|NumRows|UnitCreatePoint|NaturalRallyPoint)\s*=[^;\r\n]*'
def objects(F):
    """object -> its lines of size and exits"""
    R={}
    for k,v in F.items():
        if k.lower().startswith('data\\ini\\object\\'):
            for a in re.finditer(r'(?ms)^Object\s+(\S+)(.*?)^End\b',v.decode('latin1')): R[a[1]]=[x.split('=')[0].strip()+'='+x.split('=')[1].strip() for x in re.findall(GEO,a[2])]
    return R
def allfiles(F,log=print):
    F=dict(F); own={}; want={}; bad=0
    for name,f in STEP:
        t=time.time(); before=objects(F); new=f(F); key={k.lower():k for k in F}; n=0
        for k,v in new.items():
            o=key.get(k.lower(),k)
            if F.get(o)==v: continue
            n+=1
            if not k.lower().endswith('.ini') and own.get(k.lower(),name)!=name: bad+=1; log('BAD',k,'belongs to',own[k.lower()],'and to',name)
            own[k.lower()]=name; F[o]=v
        now=objects(F); want.update({o:g for o,g in now.items() if before.get(o,g)!=g or (o not in before and g)}); log(f'{name:22} {n:3} files {time.time()-t:.0f}s')
    now=objects(F); lost=[o for o,g in want.items() if now.get(o)!=g]; bad+=len(lost); lost and log('BAD lost',lost); return F,bad
if __name__=='__main__':
    F,bad=allfiles(pack.read(BASE)); low={k.lower() for k in F}; import model as M; no=set(); N=0
    for k,v in F.items():
        if k.lower().endswith('.w3d') and any(t in v.lower() for t in (b'zhb_',)):
            N+=1; no|={t.lower() for x in M.Model('x',v).mesh for t in x.tex if t.lower().startswith('zhb') and not {'art\\textures\\'+t.lower()[:-4]+e for e in ('.dds','.tga')}&low}
    pack.write(W+'all_new.big',F); print('archive',os.path.getsize(W+'all_new.big')>>20,'MB,',len(F),'files;',N,'building models, pictures missing:',sorted(no) or 0,'; wrong',bad)
