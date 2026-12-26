from cl import *
def ed(a,b): return sum(max(i2-i1,j2-j1) for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if t!='equal')
MT={}
for k in range(1,8):
    t=open(glob.glob(f'/home/user/stotrasamhita/muneo/TeX/{k}-*.tex')[0],encoding='utf8').read()
    MT[k]=[norm(x) for x in re.findall(r'\{([^{}\\]*)\}',re.sub(r'%.*','',t)) if len(x)>12]
IDX={}
for k in MT:
    d=collections.defaultdict(set)
    for n,x in enumerate(MT[k]):
        for q in zip(x,x[1:],x[2:],x[3:]): d[q].add(n)
    IDX[k]=d
def mt(k,na,nb):
    c=collections.Counter()
    for s in (na,nb):
        for q in set(zip(s,s[1:],s[2:],s[3:])):
            for n in IDX[k].get(q,()): c[n]+=1
    b=max(((max(difflib.SequenceMatcher(None,s,MT[k][n],autojunk=False).ratio() for s in(na,nb)),n) for n,_ in c.most_common(4)),default=(0,0))
    return MT[k][b[1]] if b[0]>.7 else None
def side(x,na,nb):
    if x is None: return 'none'
    v=set()
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if t=='equal': continue
        A='^'+na+'$'; B='^'+nb+'$'; X='^'+x+'$'
        g=A[max(0,i1-1):i2+3]; w=B[max(0,j1-1):j2+3]
        v.add('GP' if g in X and w not in X else 'VR' if w in X and g not in X else 'x')
    return v.pop() if len(v)==1 else 'mixed'
if __name__=='__main__':
    C=collections.Counter(); O=[]
    for a,b,r,na,nb in D:
        e=ed(na,nb)
        if e>2: continue
        s=side(mt(int(a[0][0]),na,nb),na,nb); w=wd(a[4].replace('- ',''),b[4])
        kg=min((sum(kn(g,WG)) for g,_ in w),default=0); kv=min((sum(kn(v,WV)) for _,v in w),default=0)
        x=dict(a=a,b=b,na=na,nb=nb,mt=s,w=w,kg=kg,kv=kv,sg=SY(a[4]),sv=SY(b[4])); O.append(x); C[a[0][0] in '27',s,kg>0,kv>0]+=1
    for k,v in sorted(C.items(),key=str): print(k,v)
    pickle.dump(O,open('o.pkl','wb'))
    import random; random.seed(1)
    for s in('VR','none','mixed','x'):
        L=[x for x in O if x['mt']==s]; print('##',s,len(L))
        for x in random.sample(L,min(26,len(L))): print(x['a'][1],x['w'],x['kg'],x['kv'],x['sg'],x['sv'])
