"""Centre-console outboard speedboat, rev A. x=0 transom, +x forward, y port, z up from keel. mm."""
import cadquery as cq, numpy as np, math, os
X2D=os.environ.get('PRINTER','').lower()=='x2d'      # PRINTER=x2d: fewer, longer hull pieces for a 256 x 256 x 260 mm printer
from scipy.interpolate import PchipInterpolator as P
V=cq.Vector
T=1.6; TL=1.2; SOLE=67.; LOA=740.; SEG=[0,247,494,740] if X2D else [0,200,400,580,740]; BK=SEG[-2]; NOTCH=(52.,80.); TB=10.
def box(x0,x1,y0,y1,z0,z1): return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def cyl(p,d,r,h): return cq.Solid.makeCylinder(r,h,V(*p),V(*d))
def xz(p,y0,y1): return cq.Workplane('XZ',origin=(0,y1,0)).polyline(p).close().extrude(y1-y0).val()
def plan(pts,z0,z1):
    q=pts+[(x,-y) for x,y in pts[::-1]]; return cq.Workplane('XY',origin=(0,0,z0)).polyline(q).close().extrude(z1-z0).val()
X=[0,150,300,420,500,570,630,680,715,740]
zk=P([0,430,500,560,610,655,695,722,740],[0,0,3,11,24,44,72,100,124])
bc=P(X,[84,87,86,79,68,52,33,17,7,1.6]); zc=P(X,[28.5,30.5,34,40,47,58,73,91,108,125.5])
bs=P(X,[97,101,102.5,99,90,75,55,34,17,3.5]); zs=P(X,[104,104,107,112,117,122,127,131,133.5,135])
g=lambda f,x:float(f(x))
def outer(x):
    k,b,c,s,t=g(zk,x),g(bc,x),g(zc,x),g(bs,x),g(zs,x); m=(c-k)/b; L=lambda y:k+m*y
    fw=np.clip((735-x)/90,.06,1); P_=[(0,k)]
    for f,w0,xa in((.34,5.,90),(.67,5.,30)):          # lifting strakes: flat underside, vertical step back to the hull
        w=max(.05*b,w0*fw*np.clip((x-xa+40)/60,.06,1)) if b<8 else w0*fw*np.clip((x-xa+40)/60,.06,1)
        w=min(w,.2*b); y=f*b; P_+=[(y,L(y)),(y+w,L(y)+.02),(y+w,L(y+w))]
    cf=min(5*fw,.6*b); r=2.*fw; yy=lambda z:b+cf+(s-b-cf)*(z-c)/(t-c)
    P_+=[(b,c),(b+cf,c+.02),(yy(t-4),t-4),(yy(t-4)+r,t-3.2),(s+r,t),(s*.5,t+2),]
    return P_+[(0,t+3)]+[(-y,z) for y,z in P_[:0:-1]]
def inner(x,o):
    k,b,c,s,t=g(zk,x),g(bc,x),g(zc,x),g(bs,x),g(zs,x)
    q=[(0,k),(b,c),(s,t),(0,t+.5),(-s,t),(-b,c)]; n=len(q); E=[]
    for i in range(n):
        a,d=np.array(q[i]),np.array(q[(i+1)%n]); u=(d-a)/np.linalg.norm(d-a); E.append((a+o*np.array([-u[1],u[0]]),u))
    r=[]
    for i in range(n):
        (a,u),(d,w)=E[i-1],E[i]; h=np.linalg.solve(np.array([u,-w]).T,d-a); r.append(tuple(a+h[0]*u))
    return r
def wire(x,p): return cq.Wire.makePolygon([V(x,y,z) for y,z in p],close=True)
def loft(xs,f): return cq.Solid.makeLoft([wire(x,f(x)) for x in xs],True)
ST=[0,30,60,90,130,200,250,300,350,400,450,500,540,560,580,595,610,632,655,675,695,710,725,740]
OUT=loft(ST,outer)
def cav(o,x1=690): return loft([-1e-6 if False else 0]+[s for s in ST if 0<s<x1]+[x1],lambda x:inner(x,o))
CK=[(4.,78),(150,81),(300,82),(420,78),(480,68),(530,51),(575,29),(600,11)]
cx=lambda x:float(np.interp(x,[p[0] for p in CK],[p[1] for p in CK]))
COCK=plan(CK,SOLE,200)
TUB=plan([(-1,CK[0][1]+TL)]+[(x,y+TL) for x,y in CK]+[(603.5,8)],SOLE-T,200)    # cockpit plus its own wall
VOID=cav(T).cut(box(-5,4,-130,130,-20,200)).cut(box(-5,TB,-50,50,-20,200)).cut(TUB)
VOID=VOID.cut(xz([(612,150),(700,62),(700,150)],-130,130)).cut(box(BK,BK+T,-130,130,-20,200))
hull=OUT.cut(COCK).fuse(box(3,TB,-NOTCH[0]-4,NOTCH[0]+4,SOLE-1,96)).cut(VOID).cut(box(-1,TB+1,-NOTCH[0],NOTCH[0],NOTCH[1],200))
# ---- battery hatch: raised rim on the cockpit floor, front end tapered so it prints without support ----
HX0,HX1,HW=218.,388.,31.
OP=[(HX0,HW),(HX1-21,HW),(HX1,10)]; RIM=[(HX0-T,HW+T),(HX1-20,HW+T),(HX1+T,10+T*.6)]
rim=plan(RIM,SOLE-1,SOLE+8).fuse(xz([(HX0-T-9,SOLE-.5),(HX0-T+.5,SOLE-.5),(HX0-T+.5,SOLE+8)],-HW-T,HW+T))
hull=hull.fuse(rim).cut(plan(OP,SOLE-6,SOLE+9))
# ---- steering servo drops into a pad on the floor ----
SX=74.; pad=box(SX-31,SX+31,-30,15,SOLE-1,SOLE+8).fuse(xz([(SX-41,SOLE-.5),(SX-30,SOLE-.5),(SX-30,SOLE+8)],-30,15))
hull=hull.fuse(pad).cut(box(SX-14,SX+14,-26,-15.5,SOLE-8,SOLE+9)).cut(box(SX-20.8,SX+20.8,-10.4,10.4,SOLE-8,SOLE+9))
for a in(-24.75,24.75):
    for b in(-5,5): hull=hull.cut(cyl((SX+a,b,SOLE-T-1),(0,0,1),1.15,14))
MB=[(y,z) for y in(-34,34) for z in(26,50)]                       # outboard plate bolts
for y,z in MB: hull=hull.cut(cyl((-1,y,z),(1,0,0),2.2,TB+3))
for y in(-66,66): hull=hull.cut(cyl((-1,y,SOLE+4.2),(1,0,0),4,TB+3))        # floor drains
WIRE=[(150,-22)]
prt={};kit={}; sk=-58.; ax=-62.
for i,(a,b) in enumerate(zip(SEG[:-1],SEG[1:])): prt[f'hull_{i+1}']=hull.intersect(box(a,b+(5 if b==740 else 0),-130,130,-30,200))
def ring(x0,x1,o=.35):
    z=SOLE-T-o; r=cav(T+o).cut(cav(T+o+2.6)).fuse(cav(T+o).intersect(box(0,700,-130,130,z-2.6,z)))
    r=r.intersect(box(x0,x1,-130,130,-20,z)); return r.cut(plan([(HX0-3,HW+3),(HX1+4,HW+3)],SOLE-9,SOLE))
if X2D: prt['joint_ring_1']=ring(236,258).cut(box(221,363,-24,24,12.7,60)); prt['joint_ring_2']=ring(478,493.8,1.0)
else: prt['joint_ring_1']=ring(189,211); prt['joint_ring_2']=ring(389,411,.75); prt['joint_ring_3']=ring(564,579.8,1.0)
# battery cradle, profile runs along the boat
bt=box(221,363,-27.5,27.5,0,23).cut(box(212,372,-24,24,13,60)).cut(box(234,272,-17,17,-5,60)).cut(box(312,350,-17,17,-5,60)).intersect(cav(T+.75))
for x in(244,322): bt=bt.cut(box(x,x+18,-40,40,8.8,11.2))
if X2D: bt=bt.cut(cav(T-.1).cut(cav(T+3.35)).intersect(box(235,259,-130,130,-20,60)))   # notch over joint ring 1
prt['battery_cradle']=bt; kit['battery_4S']=box(222.5,361.5,-23.5,23.5,13.2,52.5)
# outboard plate: slots allow 14 mm of height adjustment, centre left solid for your bracket's holes
mp=box(-6,0,-42,42,14,69)
for y in(-34,34):
    for z in(26,50): mp=mp.cut(box(-7,1,y-2.2,y+2.2,z-7,z+7)).cut(cyl((-7,y,z-7),(1,0,0),2.2,9)).cut(cyl((-7,y,z+7),(1,0,0),2.2,9))
prt['outboard_plate']=mp.intersect(box(-7,1,-60,60,14,69))
kit['bolts']=[cyl((-10,y,z),(1,0,0),2,26) for y,z in MB]
# floor hatch lid + console + leaning seat + bow seat + servo cover
Z=SOLE+8.4; LX0,LX1,LW=HX0-T-1.2,HX1+T+1.2,HW+T+.5
lid=box(LX0-2.2,LX1+2.2,-LW-2.2,LW+2.2,SOLE+.4,Z+2.6).cut(box(LX0,LX1,-LW,LW,SOLE,Z)).cut(xz([(LX0-3,SOLE),(LX0+.01,SOLE),(LX0+.01,SOLE+.5),(LX0-3,SOLE+.5)],-60,60))
lid=lid.cut(xz([(HX0-T-11,SOLE-1),(HX0-T-.2,SOLE-1),(HX0-T-.2,SOLE+8.6)],-60,60))
lid=lid.cut(box(304,358,-20,20,Z-1,Z+4)); 
ZL=Z+2.6
cp=[(268,ZL),(350,ZL),(338,ZL+62),(300,ZL+62),(274,ZL+34)]; ci=[(269.7,ZL-1),(348.3,ZL-1),(336.6,ZL+60.4),(300.7,ZL+60.4),(275.6,ZL+33.4)]
con=xz(cp,-31,31).cut(xz(ci,-29.4,29.4)); prt['console']=con.translate(V(22,0,0))
ws=cq.Workplane('XZ',origin=(0,29,0)).polyline([(333,ZL+62),(337.5,ZL+62),(322,ZL+88),(319.6,ZL+88)]).close().extrude(58).val(); prt['windscreen']=ws.translate(V(22,0,0))
kit['wheel']=[cq.Solid.makeTorus(10,1.4,V(305,-8,ZL+52),V(-.73,0,.68))]
st=box(206,240,-32,32,ZL,ZL+32).fuse(xz([(204,ZL+30),(211,ZL+30),(207,ZL+54),(201,ZL+54)],-32,32))
for y in(-24,-8,8,24): st=st.fuse(cyl((203,y,ZL+18),(-.12,0,1),5.2,44)).cut(cyl((203,y,ZL+26),(-.12,0,1),3.4,60))
prt['seat']=st.intersect(box(190,260,-60,60,ZL,200)).translate(V(22,0,0))
prt['hatch_lid']=lid
bw=box(430,492,-30,30,SOLE+.2,SOLE+24); prt['bow_seat']=cq.Workplane(obj=bw).edges('|Z').fillet(6).edges('>Z').chamfer(1.5).val()
sc=box(SX-46,SX+34,-37,24,SOLE+.3,SOLE+36).cut(box(SX-44.4,SX+32.4,-35.4,22.4,SOLE,SOLE+34.4)).cut(box(SX-50,SX-40,-35.4,22.4,SOLE+12,SOLE+30))
prt['servo_cover']=sc
sz=SOLE+8
kit['servo']=box(SX-20.2,SX+20.2,-10,10,sz-28,sz+10).fuse(box(SX-27.5,SX+27.5,-10,10,sz+.05,sz+2.6)).fuse(cyl((SX-10,0,sz+10),(0,0,1),3,5))
kit['servo_horn']=box(SX-13,SX-7,-3,19,sz+13,sz+15)
kit['pushrod']=cq.Solid.makeCylinder(1,1,V(0,0,0),V(1,0,0)) if 0 else (lambda A,B:cq.Solid.makeCylinder(1,(B-A).Length,A,B-A))(V(SX-10,16,sz+16),V(-34,15,sk+136))
kit['esc']=box(307,355,-19,19,ZL-2,ZL+28); kit['receiver']=box(368,380,-9,9,24,54)
# ---- outboard envelope, from the maker's published side view (242 mm tall, 122 x 73 mm cowl) ----

e=lambda z,x0,x1,w:cq.Workplane('XY',origin=((x0+x1)/2,0,z)).ellipse((x1-x0)/2,w/2).val()
co=cq.Workplane('XY',origin=((-144-22)/2,0,sk+143)).rect(122,73).extrude(99,taper=5).edges('|Z').fillet(18) if 0 else None
co=cq.Workplane('XY',origin=(-83,0,sk+143)).rect(122,72.8).extrude(99).edges('|Z').fillet(20).faces('>Z').edges().chamfer(16,13).val()
mid=cq.Workplane('XY',origin=(-80,0,sk+62)).rect(80,24).workplane(offset=40).rect(56,30).workplane(offset=36).center(-8,0).rect(60,40).workplane(offset=5.5).center(5,0).rect(116,70).loft(ruled=True).val()
low=box(-112,-58,-3.2,3.2,sk+28,sk+62).fuse(xz([(-112,sk+30),(-84,sk+30),(-98,sk),(-112,sk)],-1.6,1.6)).fuse(cyl((-121,0,sk+28),(1,0,0),5.6,62)).fuse(cq.Solid.makeCone(5.6,.5,18,V(-59,0,sk+28),V(1,0,0))).fuse(box(-126,-44,-13,13,sk+60,sk+62.5))
kit['outboard_cowl']=co; kit['outboard_leg']=mid.fuse(low).fuse(cyl((-140,0,sk+28),(1,0,0),2,24))
kit['outboard_bracket']=box(-36,-6.05,-22,22,sk+72,sk+124).fuse(cyl((ax+10,0,sk+68),(0,0,1),7,58)).fuse(box(-54,-34,-9,9,sk+72,sk+122)).fuse(box(-72,-30,-18,20,sk+127,sk+133))
def blade(k,R=22):
    ws=[]
    for r,c,tw in((3,10,62),(9,17,50),(16,18,40),(R,7,33)):
        a=math.radians(tw); ws.append(cq.Wire.makePolygon([V(X_*math.sin(a)+Z_*math.cos(a),X_*math.cos(a)-Z_*math.sin(a),r) for X_,Z_ in((-c/2,0),(0,.9),(c/2,0),(0,-.5))],close=True))
    return cq.Solid.makeLoft(ws,True).rotate(V(0,0,0),V(1,0,0),120*k)
pr=cyl((-7,0,0),(1,0,0),4.5,14)
for k in range(3): pr=pr.fuse(blade(k))
kit['prop']=pr.translate(V(-130,0,sk+28))
for n,x in(('aft',120),('fwd',430)):
    s=box(x,x+8,-72,72,-72,40).cut(loft([x-2,x+10],lambda q:[(y*1.012,z-.8) for y,z in outer(q)])).cut(box(x-1,x+9,-46,46,-60,-22))
    for y in(-58,58): s=s.cut(cyl((x-1,y,-60),(1,0,0),4.1,12))
    prt['stand_'+n]=s
