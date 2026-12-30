from cad import *
G=cq.Color(.66,.69,.72);C=cq.Color(.78,.42,.22);B=cq.Color(.2,.2,.23)
a=cq.Assembly(name='rc_speedboat_rev_A')
for k,s in prt.items(): a.add(cq.Workplane(obj=s),name=k,color=G if k.startswith(('hull','console','seat','bow','hatch','servo','wind')) else C)
for k,s in kit.items(): a.add(cq.Workplane(obj=cq.Compound.makeCompound(s) if isinstance(s,list) else s),name='BUY_'+k,color=B)
a.export('out/rc-speedboat-rev-A.step')
