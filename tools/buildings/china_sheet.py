"""china_sheet.py <folder> <model> <width> <out.jpg> <az,el,suffix>...: several views of an exported building side by side, two drawn at a time, without the game"""
import sys,subprocess,os; from PIL import Image; from concurrent.futures import ThreadPoolExecutor as T
d,base,z,out,*views=sys.argv[1:]
def one(a): k,v=a; az,el,suf=v.split(','); f=f'{out[:-4]}_{k}.png'; subprocess.run([sys.executable,'china_view.py',f,az,el,suf,''],env={**os.environ,'VIEW':f'{d} {base} {z}'},check=True); i=Image.open(f).convert('RGB'); os.remove(f); return i
with T(2) as t: L=list(t.map(one,enumerate(views)))
w,h=L[0].size; n=2; S=Image.new('RGB',(n*w,-(-len(L)//n)*h)); [S.paste(i,(k%n*w,k//n*h)) for k,i in enumerate(L)]; S.thumbnail((2000,2000)); S.save(out)
