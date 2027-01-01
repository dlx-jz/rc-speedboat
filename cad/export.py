import pickle,trimesh,numpy as np,os,glob
from trimesh.transformations import rotation_matrix as R
D=pickle.load(open('mesh.pkl','rb'));M=D['parts'];H=np.pi/2
X2D=os.environ.get('PRINTER','').lower()=='x2d'; B,BZ=(250,250) if X2D else (212,215); OUT='out/print-parts-x2d' if X2D else 'out/print-parts'
os.makedirs(OUT,exist_ok=True)
for f in glob.glob(OUT+'/*.stl'): os.remove(f)
up=R(-H,[0,1,0]); dn=R(H,[0,1,0]); fl=R(np.pi,[1,0,0]); I=np.eye(4); sd=R(H,[1,0,0]); tot={}
def ori(k):
    if k.startswith(('hull','joint','stand','battery','outboard')): return up
    if k in('hatch_lid','console','servo_cover'): return fl
    if k=='windscreen': return sd
    return I
for k,m in sorted(M.items()):
    q=m.copy(); q.apply_transform(ori(k)); q.apply_translation(-q.bounds[0]); e=q.extents
    n=q.face_normals[:,2]; z=q.triangles_center[:,2]; a=q.area_faces; bad=(n<-.77)&(z>.4)
    c='grey' if k.startswith(('hull','console','seat','bow','hatch','servo','wind')) else 'copper'
    v=m.volume/1000; sh=min(v,m.area/100*.126); g=1.27*(sh+.15*(v-sh)); tot[c]=tot.get(c,0)+g
    q.export(f'{OUT}/PETG_{c}__{k}.stl')
    print(f'{k:16s} {e[0]:6.1f}{e[1]:7.1f}{e[2]:7.1f} base {a[(n<-.99)&(z<.05)].sum()/100:6.1f}cm2 overhang>50deg {a[bad].sum()/100:5.1f}cm2 {g:5.0f} g {"" if max(e[0],e[1])<=B and e[2]<=BZ else "NOFIT"}')
print('PETG grams',{k:round(v) for k,v in tot.items()})
trimesh.util.concatenate([m for k,m in M.items() if not k.startswith('stand')]+list(D['kit'].values())).export(f'out/rc-speedboat-rev-A-complete{"-x2d" if X2D else ""}.stl')
