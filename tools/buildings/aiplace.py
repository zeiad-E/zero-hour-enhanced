"""aiplace.py: room for the bigger American buildings in the computer's building lists (default\\aidata.ini).
The rule is the engine's own (BuildAssistant.cpp, isLocationClearOfObjects): a computer player leaves 30 around what it builds, and 30 more on the short axis of the neighbour.
places(text) -> the text with new places: buildings around a war factory or an airfield are pushed apart as little as possible until the rule holds; the command center stays"""
import sys, os, re, math, numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../vehicles']; import w3d
AI='data\\ini\\default\\aidata.ini'; NEW={'CommandCenter':(72,84),'Barracks':(66,53),'WarFactory':(74,94),'Airfield':(132,92)}; E=30.
def objects():
    G={}; num=lambda t:float(re.match(r'-?\d*\.?\d*',t)[0] or 0)
    for f in w3d.index():
        if f.startswith('data\\ini\\object\\') and f.endswith('.ini'):
            for a in re.finditer(r'(?ms)^Object\s+(\S+)(.*?)^End\b',w3d.data(f).decode('latin1')):
                q=lambda n:re.search(rf'(?m)^\s*{n}\s*=\s*([^;\s]+)',a[2]); g=q('Geometry')
                if g: M=num(q('GeometryMajorRadius')[1]); N=q('GeometryMinorRadius'); b=g[1].upper()=='BOX'; G[a[1]]=(M,num(N[1]) if b and N else M,b)
    return G
def box(x,y,ang,M,N): c,s=math.cos(ang),math.sin(ang); return [(x+u*c-v*s,y+u*s+v*c) for u,v in ((-M,-N),(M,-N),(M,N),(-M,N))]
def gap(A,B):
    """distance between two turned boxes along the best dividing line (below 0: they overlap), and that line from A to B"""
    best=(-1e9,None)
    for P in (A,B):
        for i in range(2):
            e=np.subtract(P[i+1],P[i]); n=np.array([-e[1],e[0]])/np.linalg.norm(e); a=[np.dot(p,n) for p in A]; b=[np.dot(p,n) for p in B]
            for v,m in ((min(b)-max(a),n),(min(a)-max(b),-n)): best=max(best,(v,tuple(m)),key=lambda t:t[0])
    return best
def size(G,n,new): return next((v for k,v in NEW.items() if new and k in n),G[n][:2])
def rule(G,a,b,new=True):
    """the worse of both orders of building: a next to b, b next to a"""
    R=[]
    for p,q,s in ((a,b,1),(b,a,-1)):
        M,N=size(G,p['n'],new); m,n=size(G,q['n'],new); v,d=gap(box(*p['at'],p['ang'],M+E,N+E),box(*q['at'],q['ang'],m,n+(E if G[q['n']][2] else 0))); R.append((v,np.array(d)*s))
    return min(R,key=lambda t:t[0])
def places(s,log=print):
    G=objects(); A=[*re.finditer(r'(?mi)^[ \t]*SkirmishBuildList[ \t]+(\S+)',s)]; new=[]
    for a,z in zip(A,[x.start() for x in A[1:]]+[len(s)]):
        if 'merica' not in a[1]: continue
        L=[]
        for m in re.finditer(r'(?ms)^[ \t]*Structure\s+(\S+)(.*?)^[ \t]*END\b',s[a.end():z],re.I): l=re.search(r'Location\s*=\s*X:\s*([-\d.]+)\s*Y:\s*([-\d.]+)',m[2],re.I); g=re.search(r'Angle\s*=\s*([-\d.]+)',m[2],re.I); o=a.end()+m.start(2); L.append(dict(n=m[1],at=np.array([float(l[1]),float(l[2])]),ang=math.radians(float(g[1])),pos=(o+l.start(),o+l.end())))
        old=[q['at'].copy() for q in L]; fac=lambda q:'WarFactory' in q['n'] or 'Airfield' in q['n']; P=[(i,j) for i in range(len(L)) for j in range(i)]; want={p:0. if fac(L[p[0]]) or fac(L[p[1]]) else min(0.,rule(G,L[p[0]],L[p[1]],False)[0]) for p in P}; w=[0 if 'CommandCenter' in q['n'] else .5 if min(size(G,q['n'],True))>35 else 1. for q in L]
        before=[(L[i]['n'],L[j]['n'],round(rule(G,L[i],L[j])[0])) for i,j in P if want[i,j]==0 and (fac(L[i]) or fac(L[j])) and rule(G,L[i],L[j])[0]<0]
        for _ in range(600):
            worst=0
            for i,j in P:
                v,d=rule(G,L[i],L[j]); k=want[i,j]-v
                if k>.3 and w[i]+w[j]: worst=max(worst,k); L[i]['at']=L[i]['at']-d*(k+.1)*.5*w[i]/(w[i]+w[j]); L[j]['at']=L[j]['at']+d*(k+.1)*.5*w[j]/(w[i]+w[j])
            if worst<.5: break
        mv=[np.linalg.norm(q['at']-o) for q,o in zip(L,old)]; log(f'{a[1]}: {len(L)} buildings, too close to a war factory or airfield before {len(before)} {sorted(set(round(b[2]) for b in before))}, left {worst:.1f}; moved {sum(m>1 for m in mv)}, farthest {max(mv):.0f} ({L[int(np.argmax(mv))]["n"]}), factories '+str([round(m) for m,q in zip(mv,L) if fac(q)]))
        new+=[(q['pos'],f"Location = X:{q['at'][0]:.2f} Y:{q['at'][1]:.2f}") for q,m in zip(L,mv) if m>1]
    for (i,j),t in sorted(new,reverse=True): s=s[:i]+t+s[j:]
    return s
if __name__=='__main__': places(w3d.data(AI).decode('latin1'))
