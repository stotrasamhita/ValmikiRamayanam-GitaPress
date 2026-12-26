import sys,re,glob,collections,os,subprocess
W='/tmp/claude-0/s/862778866774/scratchpad/work'; os.chdir(W); sys.path[:0]=[W+'/hs',W]
from lib import norm,G
PG={}
for k in range(1,8):
    pg=0; d=collections.defaultdict(str)
    for l in open(glob.glob(G+f'/full/{k}-*.txt')[0],encoding='utf8'):
        m=re.match(r'=== page (\d+)',l)
        if m: pg=int(m[1])
        d[pg]+=norm(l)
    PG[k]=d
IX={k:collections.defaultdict(set) for k in PG}
for k,d in PG.items():
    for p,t in d.items():
        for i in range(len(t)-6): IX[k][t[i:i+7]].add(p)
def page(k,line,near=None):
    q=norm(line); c=collections.Counter(p for i in range(len(q)-6) for p in IX[k].get(q[i:i+7],()))
    if not c: return None
    m=max(c.values()); b=[p for p in c if c[p]>=m*.95]
    return min(b,key=lambda p:abs(p-near)) if near else min(b)
