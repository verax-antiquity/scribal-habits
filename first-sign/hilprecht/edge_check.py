"""Review check, chosen before running. Tablets are curved and the boxes are on flat pictures. A sign on the left curve looks narrower.
If fuller lines start further left, the first sign would look squeezed with no planning.
x: how far left of the column's usual start the line starts, in usual sign widths (negative = further left).
1 does load go with x?  2 first-sign slope on load with x (and x squared) held still  3 only lines starting within a quarter sign of the usual start
4 the second sign, away from the edge  5 lines starting at or right of the usual start
Usage: python3 -I edge_check.py translit.csv PROJECTDIR   |   edge_check.py ht.csv PROJECTDIR elam"""
import sys, os, collections, statistics as st, random, io, contextlib, runpy
P=sys.argv[2]; sys.path.insert(0,P)
if len(sys.argv)>3:
    import importlib.util as u
    s=u.spec_from_file_location('load',os.path.join(P,'..','haft-tappeh','load.py'));m=u.module_from_spec(s);sys.modules['load']=m;s.loader.exec_module(m)
    m.tablet=lambda r:r['ID'].rsplit('_',1)[0].strip();m.half=lambda t:1;m.box=lambda b:(b[0],b[0]+b[2],b[1],b[1]+b[3])
sys.argv=sys.argv[:2]
import numpy as np
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(os.path.join(P,'debunk_wrapped.py'),run_name='__main__')
from planning import table
X=g['X']; T=table([r['v'] for r in X]); i=0
for r in X:
    r['S']=T[i+1][2:]; i+=len(r['v'])
C=collections.defaultdict(list)
for r in X: C[r['col']].append(r)
for v in C.values():
    m=st.median(r['v'][0]['x0'] for r in v); w=st.median(z['x1']-z['x0'] for r in v for z in r['v'])
    for r in v: r['x']=(r['v'][0]['x0']-m)/w
def fit(Z,key='F',hold=True):
    y=np.array([r[key][1] for r in Z]);l=np.array([r[key][0] for r in Z]);x=np.array([r['x'] for r in Z])
    M=np.column_stack([np.ones(len(y)),l]+([x,x*x] if hold else [])); return np.linalg.lstsq(M,y,rcond=None)[0]
def rng(Z,f,n=600):
    d=collections.defaultdict(list)
    for r in Z:d[r['t']].append(r)
    ts=sorted(d);R=random.Random(1);q=sorted(f([z for t in R.choices(ts,k=len(ts)) for z in d[t]]) for _ in range(n))
    return f'{f(Z):+.3f} ({q[int(.025*n)]:+.3f} to {q[int(.975*n)]:+.3f}), {len(Z)} lines'
for nm,Z in(('all lines',X),('one-row lines',[r for r in X if r['one']])):
    print('==',nm)
    print('1 start position against load, slope',rng(Z,lambda q:np.polyfit([r['F'][0] for r in q],[r['x'] for r in q],1)[0]))
    print('  narrower when further left? squeeze on x, slope',rng(Z,lambda q:np.polyfit([r['x'] for r in q],[r['F'][1] for r in q],1)[0]))
    print('  first sign, as in the paper',rng(Z,lambda q:fit(q,hold=False)[1]))
    print('2 first sign, start held still',rng(Z,lambda q:fit(q)[1]))
    N=[r for r in Z if abs(r['x'])<=.25]; print('3 starting within a quarter sign of usual',rng(N,lambda q:fit(q,hold=False)[1]))
    print('4 second sign',rng(Z,lambda q:fit(q,'S',False)[1]))
    print('5 starting at or right of the usual start',rng([r for r in Z if r['x']>=0],lambda q:fit(q,hold=False)[1]))
