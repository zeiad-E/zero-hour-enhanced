"""china_aiplace.py: room for the bigger Chinese buildings in the computer's building lists (default\\aidata.ini): China and its three generals (the Boss general has no list of its own).
Same rule and same search as aiplace.py, which looks only at lists with 'merica' in their name; so the names are changed for the run and put back afterwards"""
import re, aiplace, w3d; from aiplace import AI
NEW={'CommandCenter':(71,76),'WarFactory':(69,84),'Barracks':(47,57),'Airfield':(134,95)}
BLOCK=re.compile(r'(?ms)^[ \t]*SkirmishBuildList[ \t]+(China\w*).*?^[ \t]*END ;SkirmishBuildList',re.I)
def places(s,log=print):
    old={m[1]:m[0] for m in BLOCK.finditer(w3d.data(AI).decode('latin1'))}; assert len(old)==4; s=BLOCK.sub(lambda m:old[m[1]],s)        # always from the game's own places, so that a second run changes nothing
    ren=lambda t,a,b:re.sub(rf'(?mi)^([ \t]*SkirmishBuildList[ \t]+){a}',lambda m:m[1]+b,t); old=aiplace.NEW; aiplace.NEW=NEW
    try: r=aiplace.places(ren(ren(s,'America','@US@'),'China','@merica@China'),log)
    finally: aiplace.NEW=old
    return ren(ren(r,'@merica@China','China'),'@US@','America')
if __name__=='__main__':
    a=w3d.data(AI).decode('latin1'); us=aiplace.places(a,lambda *_:None); b=places(us)
    L=[(x,y) for x,y in zip(us.split('\n'),b.split('\n')) if x!=y]; print('lines',len(us.split('\n')),len(b.split('\n')),'changed',len(L),'only places',all('Location' in x and 'Location' in y for x,y in L)); again=places(b,lambda *_:None); print('second run changes',sum(x!=y for x,y in zip(b.split('\n'),again.split('\n'))))
