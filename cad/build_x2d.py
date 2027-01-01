"""python build_x2d.py [set ...] -> work/<set>_x2d.pkl meshes

X2D-specific build script for rc-speedboat.
Generates 3 hull sections instead of 5 for Bambu Lab X2D (256mm bed).

Usage:
  python build_x2d.py      # Build all X2D parts
  python build_x2d.py cad_x2d   # Build X2D hull sections only
"""
import sys,pickle,importlib,trimesh,os,numpy as np
os.makedirs('work',exist_ok=True)

# Set path for cad_x2d module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Default modules to build
DEFAULT_MODULES = ['cad_x2d']

for n in sys.argv[1:] or DEFAULT_MODULES:
    m = importlib.import_module(n.replace('.py', ''))
    D = {}
    for g in ('PARTS', 'GAUGE', 'EXTRA', 'SHOW'):
        for k, w in getattr(m, g, {}).items():
            s = w.combine().val() if w.size() > 1 else w.val()
            v, t = s.tessellate(.06, .2)
            q = trimesh.Trimesh([x.toTuple() for x in v], t, process=True)
            q.merge_vertices(digits_vertex=5)
            q.update_faces(q.nondegenerate_faces())
            q.fix_normals()
            nb = len(q.split(only_watertight=False))
            D.setdefault(g, {})[k] = q
            print(f'{n:7s}{k:26s}', q.extents.round(1), f'{q.volume/1000:6.1f}cm3', 'sealed' if q.is_watertight else 'OPEN', 'bodies', nb, 'valid' if s.isValid() else 'INVALID')
    pickle.dump(D, open(f'work/{n}_x2d.pkl', 'wb'))
