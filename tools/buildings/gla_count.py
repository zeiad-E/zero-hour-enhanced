"""gla_count.py: how many triangles of the light GLA command center come from which shape; builds only, draws nothing. Arguments as gla_gameb.py"""
import sys, os, collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import lowkit as L
N=collections.Counter(); K_=collections.Counter(); old=L.poly; last=None
def poly(g,F,*a,**k):
    F=list(F); f=sys._getframe(1); name=None
    while f:
        n=f.f_code.co_name
        if n.endswith('_') and f.f_code.co_filename.endswith('gla_light.py'): name=n; break
        f=f.f_back
    N[g,name or 'own']+=sum(len(q)-2 for q in F); K_[g,name or 'own']+=1; return old(g,F,*a,**k)
L.poly=poly; import gla_gameb as B
T=collections.Counter(); S=collections.Counter()
for (g,n),v in N.items(): T[g]+=v; S[n]+=v
print('SUM',sum(T.values()),'without fort',sum(T.values())-T['fort'],'team',2*len(B.TEAM),'cut',2*sum('#' not in k for k,_ in L.CUTS),'shadow',sum(2*len(a[0])*(len(a)-1)+2*len(a[0])-4 for a in B.SH))
for g,v in T.most_common(): print(f'{g:9}{v:5}  '+', '.join(f'{n} {N[g,n]}/{K_[g,n]}' for (h,n),_ in N.most_common() if h==g))
print('BY SHAPE',dict(S.most_common()))
for a in B.SH: print('SH',len(a),len(a[0]),[round(x,0) for x in a[0][0]][:3],end=' ')
