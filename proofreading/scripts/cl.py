from al2 import *
D=pickle.load(open('d.pkl','rb'))
# corpus of both Rāmāyaṇas as extra evidence for a word (outside the line itself)
def words(R):
    c=collections.Counter()
    for f in glob.glob(R+'/TeX/*/*.tex'):
        t=re.sub(r'%.*','',open(f,encoding='utf8').read())
        for x in re.findall(r'\{([^{}]*)\}',t):
            for w in x.split(): c[key(w)]+=1
    return c
WG,WV=words(GP),words(VR)
def wd(a,b):
    ta,tb=a.split(),b.split(); 
    na,nb=[norm(x) for x in ta],[norm(x) for x in tb]; o=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if op!='equal' and norm(''.join(ta[i1:i2]))!=norm(''.join(tb[j1:j2])): o.append((' '.join(ta[i1:i2]),' '.join(tb[j1:j2])))
    return o
def kn(ph,own): # how well attested is a phrase: min over words, gold + the other places
    return min(((G(w),own[key(w)]-1) for w in ph.split()),default=(0,0),key=lambda t:t[0]*3+t[1])
if __name__=='__main__':
    C=collections.Counter(); E=collections.defaultdict(list); rows=[]
    for a,b,r,na,nb in D:
        o=wd(a[4].replace('- ',''),b[4])
        sa,sb=SY(a[4]),SY(b[4])
        for g,v in o:
            kg,kv=kn(g,WG),kn(v,WV); ag=kg[0]*3+kg[1]; av=kv[0]*3+kv[1]
            t=('GP ok' if ag>0 else 'GP ?')+' / '+('VR ok' if av>0 else 'VR ?')
            C[a[0][0],t]+=1; C[t]+=1; E[t].append((a[0],a[1],g,kg,v,kv,sa,sb,len(o)))
    for k,v in sorted(C.items(),key=str): print(k,v)
    import random; random.seed(4)
    for t in E:
        print('##',t)
        for x in random.sample(E[t],min(22,len(E[t]))): print(*x)
    pickle.dump(dict(E),open('e.pkl','wb'))
