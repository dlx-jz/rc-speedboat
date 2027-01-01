import pickle,numpy as np,trimesh,math,os
D=pickle.load(open('mesh.pkl','rb')); M,K,O=D['parts'],D['kit'],D['outer']
# masses g : PETG 1.27, LW-PLA foamed .6 ; thin shells solid, thick slabs = 2 walls + infill
PET,LW=1.27,.60; I=[]
def add(n,m,c): I.append((n,m,np.array(c)))
for k,m in M.items():
    if k.startswith('stand'): continue
    v=m.volume/1000; a=m.area/100; lw=False; d=LW if lw else PET
    shell=min(v,a*(.084 if lw else .126)); g=d*(shell+.15*(v-shell)); add(k,g,m.center_mass if not k.startswith('hull') else m.center_mass)
for k,m in K.items():
    c=m.bounds.mean(0); w=next((w for p,w in [('outboard_cowl',330),('outboard_leg',260),('outboard_bracket',70),('prop',25),('battery',500),('servo_horn',3),('servo',55),('esc',120),('receiver',15),('pushrod',5),('bolts',20),('wheel',2)] if k.startswith(p)),0); add(k,w,c)
add('glue, wiring, hoses, paint',200,(260,0,45))
W=sum(i[1] for i in I); G=sum(i[1]*i[2] for i in I)/W
pr=sum(i[1] for i in I if i[0] in M); lwm=sum(i[1] for i in I if False)
print(f'mass {W:.0f} g  printed {pr:.0f} (cabin set {lwm:.0f})  CG x{G[0]:.0f} y{G[1]:.1f} z{G[2]:.1f}')
import manifold3d as mf,sys
HULL=D['dry'] if 'dry' in sys.argv else O
MO=mf.Manifold(mf.Mesh(np.asarray(HULL.vertices-G,np.float32),np.asarray(HULL.faces,np.uint32)))
def cen(m):
    q=m.to_mesh(); t=trimesh.Trimesh(q.vert_properties[:,:3],q.tri_verts,process=False); return t.center_mass
def fl(trim,heel):          # degrees; +trim = bow up. body rotated about CG, water stays level
    r=MO.rotate([heel,-trim,0]); lo,hi=-60,60
    for _ in range(22):
        z=(lo+hi)/2; v=r.trim_by_plane([0,0,-1],-z).volume()/1000
        lo,hi=(z,hi) if v<W else (lo,z)
    return z,cen(r.trim_by_plane([0,0,-1],-z))
def bal(heel):              # trim angle where buoyancy sits under the CG
    lo,hi=-8,8
    for _ in range(14):
        t=(lo+hi)/2; z,c=fl(t,heel); lo,hi=(t,hi) if c[0]>0 else (lo,t)
    return t,z,c
if sys.argv[1]=='float':
    t,z,q=bal(0); w=z+G[2]; tr=math.radians(t); at=lambda x:w-(x-G[0])*math.tan(tr)
    print(sys.argv[2],'at rest: bow up',round(t,2),'deg; water height above keel: transom',round(at(0),1),' midships',round(at(370),1),' floor',D['sole'],' stern notch',D['notch'])
    print('  LCG % of hull from transom',round(G[0]/7.4,1))
    for h in(10,20,30,45,60):
        t2,z2,c2=bal(h); print('  heel',h,'righting arm mm',round(-c2[1],1),end='')
        hr=math.radians(h); zg=lambda x,y,zz:(y-G[1])*math.sin(-hr)+(zz-G[2])*math.cos(hr); print('  gunwale above water mm',round(zg(200,99,105)-z2) )
    sys.exit()
# collisions
A={**M,**K}; keys=[k for k in A if not k.startswith('stand')]
ok=[('outboard','outboard'),('outboard','prop'),('servo','servo_horn'),('servo_horn','pushrod'),('bolts','outboard_plate'),('pushrod','outboard_bracket')]
n=0
for i,a in enumerate(keys):
    for b in keys[i+1:]:
        x,y=A[a].bounds,A[b].bounds
        if (x[0]>y[1]).any() or (y[0]>x[1]).any() or any((a.startswith(p) and b.startswith(q)) or (a.startswith(q) and b.startswith(p)) for p,q in ok): continue
        try: v=trimesh.boolean.intersection([A[a],A[b]],engine='manifold').volume
        except Exception as e: v=-1
        if abs(v)>12: print('HIT',a,b,round(v)); n+=1
print('collisions',n)
for k,m in M.items():
    e=sorted(m.extents); 
    if e[2]>(250 if os.environ.get('PRINTER','').lower()=='x2d' else 218): print('TOO BIG',k,e)
