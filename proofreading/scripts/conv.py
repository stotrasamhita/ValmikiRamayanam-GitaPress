from al import *
import pickle
def gplines():
    for f in sorted(glob.glob(GP+'/TeX/*/*.tex')):
        L=open(f,encoding='utf8').read().split('\n')
        for n,l in enumerate(L):
            if l[:1]!='{': continue
            m=next((m for x in L[n:n+6] for m in [re.search(r'%(\d\S+)',x)] if m),None)
            yield f[len(GP)+1:],n+1,m[1] if m else '?',re.sub(r'\}.*','',l[1:])
LL=list(gplines())
def ofw(w):
    n=w.replace('एे','ऐ').replace('मूर्ध्नि्न','मूर्ध्नि').replace('भु्ङ्क्ते','भुङ्क्ते')
    n=re.sub(r'([िु े])्([क-ह])',r'्\2\1',n)
    n=re.sub(r'ल्लँ','ँल्ल',n); n=re.sub(r'ल्लो?ँ',lambda m:'ँल्लो' if 'ो' in m[0] else 'ँल्ल',n)
    return n
W=[]  # file,line,verse,cur,prop,kind
for f,n,v,t in LL:
    for w in t.split():
        p=ofw(w)
        if p!=w: W.append((f,n,v,w,p,'candrabindu' if 'ँ' in w else 'order'))
# long ṝ: from the source lines
cl=lambda s:re.sub(r'([ािीुूृेैोौंः])\1+',r'\1',re.sub(r'\s+',' ',s))
src=[]
for k,f in enumerate(sorted(glob.glob(GP+'/source/*.txt')),1):
    for l in open(f,encoding='utf8'):
        if 'ृृ' in l: src.append((k,l.strip()))
miss=[]
for k,l in src:
    c=re.sub(r'[।॥०-९*]+',' ',cl(l)).split(); o=re.sub(r'[।॥०-९*]+',' ',re.sub(r'\s+',' ',l)).split()
    for a,b in zip(c,o):
        if 'ृृ' not in b or b.startswith('शृृ'): continue
        h=[(sum(x in t.split() for x in c),f,n,v) for f,n,v,t in LL if v[0]==str(k) and a in t.split()]
        if not h: miss.append((k,a,l)); continue
        s,f,n,v=max(h); p=re.sub('ृृ+','ॄ',b); p=re.sub(r'([ािीुूेैोौंः])\1+',r'\1',p)
        p=p.replace('तॄर्न्','र्तॄन्'); W.append((f,n,v,a,p,'ṝ'))
# reph + i + anusvāra
for k,p,t,b in pickle.load(open('dot.pkl','rb')):
    if 'सर्गः' in t or 'सर्ग' in t or 'काव्ये' in t or 'कशततमः' in t: continue
    ws=re.sub(r'[।॥०-९]+',' ',t).split(); i=0
    for w in ws:
        def r(m):
            global i; d=b[i]; i+=1; return m[0]+('ं' if d else '')
        q=re.sub(r'र्(?:[क-ह]्)*[क-ह]ि',r,w)
        if q!=w:
            h=[(sum(x in tt.split() for x in ws),f,n,v) for f,n,v,tt in LL if v[0]==str(k) and w in tt.split()]
            if not h: miss.append((k,w,t)); continue
            s,f,n,v=max(h); W.append((f,n,v,w,q,'anusvāra'))
for f,n,v,t in LL:
    for a,b in (('चधन्विनौ','च धन्विनौ'),('निशम्यच','निशम्य च'),('वाग्भिरग्रयाभिरभितुष्टाव','वाग्भिरग्र्याभिरभितुष्टाव')):
        if a in t.split(): W.append((f,n,v,a,b,'other'))
if __name__=='__main__':
    print(collections.Counter(w[5] for w in W),len(set(W)),'missing',miss)
    for k in('ṝ','anusvāra','candrabindu','other'): print(k,[(w[2],w[3],w[4]) for w in W if w[5]==k])
    print([(w[3],w[4]) for w in W if w[5]=='order'][::4])
    print('left bad',[w for w in W if re.search(r'[ािीुूृेैोौ]्',w[4])])
    print('gray', sorted({w for _,_,v,t in LL for w in t.split() if re.search(r'[गछटदजघ]्रय[ािीुूेैोंः]?',w) and 'अग्र' in w}))
    pickle.dump(W,open('conv.pkl','wb'))
