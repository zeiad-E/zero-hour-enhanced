from PIL import Image
T=['green','dry','lava','swamp','war','snow']; c=Image.new('RGB',(6*310,4*310))
for i,t in enumerate(T):
    for j,p in enumerate(('open','open2','floor','slope')):
        im=Image.open(f'themes/{t}_{p}.png'); w=Image.new('RGB',(1024,1024)); [w.paste(im,(x*512,y*512)) for x in (0,1) for y in (0,1)]; c.paste(w.crop((128,128,896,896)).resize((306,306)),(i*310,j*310))
c.save('../perf/work/ground.png')
