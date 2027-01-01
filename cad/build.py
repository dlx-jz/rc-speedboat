import time;t0=time.time()
from cad import *
import trimesh,pickle
def mesh(s,tol=.06):
    v,f=s.tessellate(tol,.25); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(digits_vertex=5); return m
M={k:mesh(s) for k,s in prt.items()}
K={k:(trimesh.util.concatenate([mesh(q,.1) for q in s]) if isinstance(s,list) else mesh(s,.1)) for k,s in kit.items()}
for k,m in M.items():
    e=m.extents;n=len(m.split(only_watertight=False)); print(f'{k:18s} {e[0]:6.1f}{e[1]:7.1f}{e[2]:7.1f} vol {m.volume/1000:7.1f} area {m.area/100:6.0f} wt {m.is_watertight} valid {prt[k].isValid()} bodies {n}{"  <<<" if n>1 or not m.is_watertight else ""}')
full=OUT.cut(COCK).cut(box(-1,TB+1,-NOTCH[0],NOTCH[0],NOTCH[1],200))
print('air below floor ml',round(VOID.Volume()/1000),'bow sealed',round(VOID.intersect(box(BK+2,740,-130,130,-20,200)).Volume()/1000))
pickle.dump(dict(parts=M,kit=K,outer=mesh(full),dry=mesh(OUT.cut(box(-1,TB+1,-NOTCH[0],NOTCH[0],NOTCH[1],200))),sole=SOLE,notch=NOTCH[1]),open('mesh.pkl','wb')); print('t',round(time.time()-t0,1))
