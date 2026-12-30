import vtk,pickle,numpy as np,sys
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
D=pickle.load(open('mesh.pkl','rb'));M,K=D['parts'],D['kit']
GREY=(.66,.69,.72);COP=(.78,.42,.22);LT=(.80,.82,.84)
def act(m,c,o=1,sh=(0,0,0),sp=.25):
    pd=vtk.vtkPolyData();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.asarray(m.vertices)+sh,deep=1));pd.SetPoints(p)
    f=np.hstack([np.full((len(m.faces),1),3),m.faces]).astype(np.int64).ravel();ca=vtk.vtkCellArray();ca.SetCells(len(m.faces),numpy_to_vtkIdTypeArray(f,deep=1));pd.SetPolys(ca)
    n=vtk.vtkPolyDataNormals();n.SetInputData(pd);n.SetFeatureAngle(28);n.SplittingOn();q=vtk.vtkPolyDataMapper();q.SetInputConnection(n.GetOutputPort());a=vtk.vtkActor();a.SetMapper(q);r=a.GetProperty();r.SetColor(*c);r.SetOpacity(o);r.SetSpecular(sp);r.SetSpecularPower(30);r.SetAmbient(.2);r.SetDiffuse(.8);return a
def pc(k):
    if k.startswith(('hull','bow')): return GREY
    if k=='windscreen': return (.25,.3,.35)
    if k.startswith(('console','seat','hatch','servo_c')): return LT
    return COP
def kc(k):
    for p,c in(('outboard_cowl',(.16,.17,.19)),('outboard_leg',(.3,.31,.34)),('outboard_b',(.55,.56,.6)),('prop',(.85,.85,.88)),('battery',(.3,.32,.75)),('esc',(.12,.12,.14)),('receiver',(.1,.35,.2)),('servo',(.12,.12,.13)),('pushrod',(.85,.85,.88)),('bolts',(.85,.85,.88)),('wheel',(.1,.1,.1))):
        if k.startswith(p): return c
def shot(fn,it,pos,foc,up=(0,0,1),par=None,size=(1600,1000),ang=25):
    r=vtk.vtkRenderer();r.SetBackground(.93,.95,.97);r.SetBackground2(.62,.72,.8);r.GradientBackgroundOn();[r.AddActor(a) for a in it]
    w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetMultiSamples(0);w.SetAlphaBitPlanes(1);r.SetMaximumNumberOfPeels(40);r.SetUseDepthPeeling(1);r.UseFXAAOn();w.SetSize(*size);w.AddRenderer(r);c=r.GetActiveCamera();c.SetPosition(*pos);c.SetFocalPoint(*foc);c.SetViewUp(*up)
    if par: c.ParallelProjectionOn();c.SetParallelScale(par)
    else: c.SetViewAngle(ang)
    
    hl=vtk.vtkLight();hl.SetLightTypeToHeadlight();hl.SetIntensity(.55);r.AddLight(hl)
    for q,i in(((600,-1500,2500),.62),((-1500,1500,1500),.25)):
        l=vtk.vtkLight();l.SetLightTypeToSceneLight();l.SetPosition(*q);l.SetFocalPoint(400,0,0);l.SetPositional(0);l.SetIntensity(i);r.AddLight(l)
    r.ResetCameraClippingRange();w.Render();g=vtk.vtkWindowToImageFilter();g.SetInput(w);g.ReadFrontBufferOff();x=vtk.vtkPNGWriter();x.SetFileName('out/'+fn);x.SetInputConnection(g.GetOutputPort());x.Write()
P=[k for k in M if not k.startswith('stand')]
full=lambda skip=(),ks=():[act(M[k],pc(k)) for k in P if not k.startswith(tuple(skip) or '~')]+[act(m,kc(k) or (.5,.5,.5)) for k,m in K.items() if not k.startswith(tuple(ks) or '~')]
gh=lambda:[act(M[k],pc(k),.18) for k in P if k.startswith('hull')]+[act(M[k],pc(k)) for k in P if not k.startswith(('hull','hatch','console','seat','bow','wind','servo_c'))]+[act(m,kc(k) or (.5,.5,.5)) for k,m in K.items() if k!='wheel']
V={'view-finished':lambda n:shot(n,full(),(1700,-1350,820),(300,0,45),ang=19,size=(1700,950)),
'view-stern':lambda n:shot(n,full(),(-1150,-780,560),(230,0,30),ang=21),
'view-side':lambda n:shot(n,full(),(300,-3000,60),(300,0,40),par=235,size=(1800,800)),
'view-below':lambda n:shot(n,full(),(500,-1100,-900),(300,0,20),ang=30),
'view-open':lambda n:shot(n,full(('hatch','console','seat','wind','servo_c','bow'),('wheel',)),(-420,-520,1050),(290,0,20),ang=30),
'view-inside':lambda n:shot(n,gh(),(-700,-1300,620),(270,0,30),ang=24),
'view-exploded':lambda n:shot(n,[act(M[k],pc(k),1,((lambda c:((c[0]-300)*.22,0,0 if k.startswith('hull') else 150 if k.startswith(('hatch','servo_c')) else 230 if k.startswith(('console','seat','bow')) else 290 if k.startswith('wind') else -110 if k.startswith('joint') else 80 if k.startswith('batt') else 0))(M[k].bounds.mean(0)))) for k in P],(1500,-1900,1000),(300,0,60),ang=24)}
V[sys.argv[1]](sys.argv[1]+'.png')
