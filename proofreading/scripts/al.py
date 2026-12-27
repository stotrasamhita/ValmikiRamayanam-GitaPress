# align the two Rāmāyaṇas sarga by sarga, by content; list word differences
import re,glob,collections,difflib,json,gzip,sys,pickle
sys.path.insert(0,'/home/user/stotrasamhita/proofreader')
from proofreader.text import key
from concurrent.futures import ProcessPoolExecutor
S=json.load(gzip.open('/home/user/stotrasamhita/proofreader/gold-index.json.gz'))['surface']
G=lambda w:sum(c for _,c in S.get(key(w),[]))
GP='/home/user/ValmikiRamayanam-GitaPress'; VR='/home/user/stotrasamhita/valmikiramayanam'
def rd(R):
    o={}
    for f in sorted(glob.glob(R+'/TeX/*/*.tex')):
        m=re.search(r'/(\d)-[^/]*/.*sarga-(\d+)(.*)\.tex',f)
        if not m or 'prakshipta' in f: continue
        t=open(f,encoding='utf8').read(); L=[]
        for b in re.finditer(r'\\\w*shloka\*?\s*\n?((?:\{[^{}]*\}(?: *%.*)?\s*)+)',t):
            k=re.search(r'%\s*(\d+-\d+-\d+)',b[1]); parts=[]
            for x in re.finditer(r'\{([^{}]*)\}',b[1]): parts.append((x[1],t.count('\n',0,b.start(1)+x.start())+1))
            L.append((k[1] if k else '?',parts,f[len(R)+1:]))
        o[int(m[1]),int(m[2])]=L
    return o
NAS=re.compile(r'[ङञणनम]्(?=[क-भ])')
def norm(s):
    s=re.sub(r'-(?=$|\s)','',s); s=re.sub(r'[ ऽ।॥\u200c\u200d-]','',s)
    s=NAS.sub('ं',s); s=re.sub(r'म्(?=$|[क-ह])','ं',s)
    M=dict(zip('आइईउऊऋएऐओऔ','ािीुूृेैोौ')); M['अ']=''
    s=re.sub(r'्([अआइईउऊऋएऐओऔ])',lambda m:M[m[1]],s)
    s=re.sub(r'ः(?=[तथ])','स्',s); s=re.sub(r'ः(?=[चछ])','श्',s); s=re.sub(r'([शषस])्(?=\1)','ः',s)
    return re.sub(r'([क-ह])्\1','\\1',s)
def sarga(a):
    k,X,Y=a
    # units: halves/lines. compare whole-sarga streams of verse texts
    f=lambda v:norm(' '.join(p[0] for p in v[1]))
    nx,ny=[f(v) for v in X],[f(v) for v in Y]; out=[]
    sm=difflib.SequenceMatcher(None,nx,ny,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': out+= [(k,'same',X[i],Y[j]) for i,j in zip(range(i1,i2),range(j1,j2))]; continue
        used=set()
        for i in range(i1,i2):
            best=max(((difflib.SequenceMatcher(None,nx[i],ny[j],autojunk=False).ratio(),j) for j in range(j1,j2) if j not in used),default=(0,None))
            if best[0]>.8: used.add(best[1]); out.append((k,'diff',X[i],Y[best[1]],best[0]))
            else: out.append((k,'onlyGP',X[i],None))
        out+=[(k,'onlyVR',None,Y[j]) for j in range(j1,j2) if j not in used]
    return out
if __name__=='__main__':
    A,B=rd(GP),rd(VR); print(len(A),len(B),sum(map(len,A.values())),sum(map(len,B.values())),set(A)^set(B))
    with ProcessPoolExecutor(3) as e: R=[x for r in e.map(sarga,[(k,A[k],B[k]) for k in sorted(A) if k in B],chunksize=10) for x in r]
    print(collections.Counter(r[1] for r in R)); pickle.dump(R,open('al.pkl','wb'))
