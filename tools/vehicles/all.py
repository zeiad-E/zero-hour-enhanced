"""every vehicle and aircraft model of the armies, with the damaged and upgraded ones; four at a time"""
import re, w3d, model as M, remake, sys, os
from concurrent.futures import ThreadPoolExecutor
def names():
    r={}
    for f in w3d.I:
        if f.startswith('data\\ini\\object\\') and f.endswith('.ini'):
            for o in re.split(r'(?m)^(?=Object(?:Reskin)?\s)',w3d.data(f).decode('latin1')):
                k=re.search(r'(?m)^\s*KindOf\s*=(.*)',o)
                if k and re.search(r'\b(VEHICLE|AIRCRAFT)\b',k[1]):
                    for x in re.findall(r'(?im)^\s*Model\s*=\s*(\w+)',o):
                        x=x.lower()
                        if x[:2] in ('av','nv','uv') and not x.endswith(('_skn','_skn2')) and not re.search('ship|amphib|convoy',x) and f'art\\w3d\\{x}.w3d' in w3d.I: r[x]=1
    return list(r)
if __name__=='__main__':
    N=sys.argv[1:] or names(); print(len(N),flush=True); remake.shine(); remake.HID=M.hidden_names(); N=[n for n in N if not os.path.exists(f'work/{n}.w3d')]
    def one(n):
        try: remake.make(n)
        except Exception as e: print(n,'ERROR',repr(e)[:300],flush=True)
    with ThreadPoolExecutor(4) as p: list(p.map(one,N))
    print('DONE')
