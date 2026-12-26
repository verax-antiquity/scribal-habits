"""Review check, chosen before running. If a repeat straddles the line change because the maker lost his place THERE, line changes should gather at the join
between the two copies and not at the two outer ends of the repeat. If they gather at the outer ends as well, repeats merely sit near line changes
(short lines, damaged edges, careful editors). Same kind-matched fair chance as linebreak.py, letter meant as in after_test.py.
python3 -I ends_check.py edh_data_text.csv PROJECTDIR"""
import sys, collections, random
sys.path.insert(0,sys.argv[2])
import linebreak as K
from load import load, place
VOW=K.VOW
def kd(cut,k):
    v=lambda x:(x[1] or x[2])[0] in VOW
    return (cut[k][4],v(cut[k-1]),v(cut[k]),v(cut[k+1]) if k+1<len(cut) else None)
def reps(r):
    cut=[x for x in r['L'] if x[2]];out=[];i=0
    while i<len(cut):
        if cut[i][1]!='' or not cut[i][3]: i+=1;continue
        j=i
        while j+1<len(cut) and cut[j+1][1]=='' and cut[j+1][3]: j+=1
        n=j-i+1;t=''.join(x[2] for x in cut[i:j+1])
        if n>1:
            for a,b,joint in((i-n,i,i),(j+1,j+1+n,j+1)):
                if a>=0 and b<=len(cut) and ''.join(x[2] for x in cut[a:b])==t: out.append((joint-n,joint,joint+n,n)); break
        i=j+1
    return cut,out
R,_=load(sys.argv[1]); S=[]; single=collections.Counter(); n=collections.Counter(); b=collections.Counter()
for r in R:
    cut,ev=reps(r); br=[None]+[cut[k][0]!=cut[k-1][0] for k in range(1,len(cut))]
    B=sum(x for x in br if x); single['repeats on texts with no line change']+=len(ev) if not B else 0; single['repeats']+=len(ev)
    if B:
        ks=[kd(cut,k) for k in range(1,len(cut))]
        for k,h in zip(ks,br[1:]): n[k]+=1;b[k]+=h
        if ev: S.append((place(r),r['half'],cut,ev,br,ks,B))
print(dict(single)); rate={k:b[k]/n[k] for k in n}
Q=collections.defaultdict(lambda:collections.defaultdict(list)); pos=collections.Counter(); inwb=collections.Counter()
for pl,h,cut,ev,br,ks,B in S:
    sc=B/sum(rate[k] for k in ks)
    for s,m,e,w in ev:
        for nm,k in(('outer start',s),('join',m),('outer end',e)):
            if 1<=k<len(cut): Q[nm][pl].append((br[k],min(1,sc*rate[ks[k-1]])))
        for k in range(s+1,e):
            if k!=m and 1<=k<len(cut): Q['inside a copy'][pl].append((br[k],min(1,sc*rate[ks[k-1]])))
for nm,D in Q.items():
    ps=sorted(D);f=lambda v:sum(x[0] for x in v)/sum(x[1] for x in v);R1=random.Random(1);v=[x for p in ps for x in D[p]]
    q=sorted(f([x for p in R1.choices(ps,k=len(ps)) for x in D[p]]) for _ in range(1000))
    print(f'{nm}: {sum(x[0] for x in v)} of {len(v)} at a line change, fair chance {sum(x[1] for x in v):.1f}, ratio {f(v):.2f} ({q[25]:.2f} to {q[974]:.2f})')
