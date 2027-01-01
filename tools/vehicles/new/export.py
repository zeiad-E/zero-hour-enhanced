"""export.py: puts the baked tank into the game's Battlemaster files (same bones, same part names) -> out/*.w3d, out/*.dds"""
import sys, os, numpy as np; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(HERE)); import model as M, shade
from remake import dds; from PIL import Image, ImageFilter
D=np.load(os.path.join(HERE,'t99.npz')); O=os.path.join(HERE,'out'); os.makedirs(O,exist_ok=True); TUR=np.array([2.506,0,7.044]); GUN=np.array([7.366,0,9.024])
for k in ('ok','hurt','dead'): im=Image.fromarray(D['img_'+k][...,:3]).filter(ImageFilter.UnsharpMask(1.6,110,2)); im.save(f'{HERE}/t99_{k}.png'); dds(im,f'{O}/zhn_t99_{k}.dds')
def weld(v,n,uv):
    v,n,uv=(a.reshape(-1,a.shape[-1]).astype('f8') for a in (v,n,uv)); key=np.round(np.concatenate([v*500,n*50,uv*4096],1)); _,f,i=np.unique(key,axis=0,return_index=True,return_inverse=True); return v[f],n[f],i.reshape(-1,3),uv[f]
def part(name,gone=()):
    v,n,uv=D[name+'_v'],D[name+'_n'],D[name+'_uv'].astype(float).copy(); k=~np.isin(D[name+'_tag'],gone); return v[k],n[k],uv[k]
def team(name):
    """a painted metal piece of the game's own team colour picture, seen from the side each face looks to"""
    v,n=D[name+'_v'],D[name+'_n']; f=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); a=np.abs(f).argmax(1); uv=np.zeros(v.shape[:2]+(2,)); lo,hi=v.reshape(-1,3).min(0),v.reshape(-1,3).max(0); w=(v-lo)/np.maximum(hi-lo,1e-6)
    for q,(i,j) in enumerate(((1,2),(0,2),(0,1))): uv[a==q]=np.stack([w[a==q][...,i],w[a==q][...,j]],-1)
    return v,n,uv*(.36,.15)+(.57,.53)
def write(file,tex,parts,shift=np.zeros(3)):
    m=M.Model(file); new={}
    for x in m.mesh:
        if x.name not in parts: continue
        v,n,uv=parts[x.name]; v,n,t,uv=weld(v,n,uv); R=x.world[:3,:3]; v=(v-shift-x.world[:3,3])@R; n=n@R
        new[x.name]=M.build(x,v,n,t,np.full(len(t),x.surf[0]),uv,tex=None if x.name.startswith('HOUSE') else tex+'.tga'); y=M.Mesh(new[x.name]); print('  ',file,x.name,'triangles',len(x.t),'->',len(y.t),'vertices',len(y.v),'open shadow',shade.leaks(x),'->',shade.leaks(y))
    open(f'{O}/{file}.w3d','wb').write(m.save(new,set()))
join=lambda *p:tuple(np.concatenate(q) for q in zip(*p)); HC={n:team(n) for n in ('HOUSECOLOR01','HOUSECOLOR02','HOUSECOLOR03')}
LOST=('skirt2L','skirt4R','drumL'); W=dict(BARREL01=part('BARREL01'),**HC)
if __name__=='__main__':
    for s,t,g in (('','ok',()),('_d','hurt',LOST)):
        write('nvbtmstr'+s,'zhn_t99_'+t,dict(CHASSIS=part('CHASSIS',g),TURRET01=part('TURRET01',('sight',) if g else ()),**W))
        write('nvbtmstrng'+s,'zhn_t99_'+t,dict(CHASSIS=part('CHASSIS',g),TURRET01=join(part('TURRET01',('sight',) if g else ()),part('NUKE')),**W))
    write('nvbtmstr_d1','zhn_t99_dead',dict(CHASSIS=part('CHASSIS',LOST+('skirt0R','skirt5L')))); write('nvbtmstr_d2','zhn_t99_dead',dict(TURRET01=part('TURRET01',('sight','gun'))),TUR); write('nvbtmstr_d3','zhn_t99_dead',dict(BARREL01=part('BARREL01')),GUN)
    import io, w3d                                       # the two pictures of the build button
    I=Image.open(HERE+'/icon.png').convert('RGB')
    for n,box in (('001',(123,99,243,195)),('004',(187,301,247,349))):
        f=f'data\\english\\art\\textures\\snuserinterface512_{n}.tga'; raw=bytearray(w3d.data(f)); im=Image.open(io.BytesIO(bytes(raw))); p=I.resize((box[2]-box[0],box[3]-box[1]),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8,80,1)).convert('RGBA'); p.putalpha(im.crop(box).getchannel('A')); im.paste(p,box[:2]); im.save(f'{O}/SNUserInterface512_{n}.tga')
