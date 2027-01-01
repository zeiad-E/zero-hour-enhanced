"""packs.py: puts the exported tank into every test archive"""
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.dirname(H)]; import pack; from trial import files
P=H+'/../../perf/work/'; N=files()
for a,b in (('t99_old','t99_new'),('t99_old','t99n2'),('t99c_old','t99c_new'),('t99d_old','t99d_new'),('t99f_old','t99f_new'),('perf_x1','t99_x1'),('perf_x4','t99_x4')): G=pack.read(P+a+'.big'); G.update(N); pack.write(P+b+'.big',G)
pack.write(P+'t99_only.big',N)
