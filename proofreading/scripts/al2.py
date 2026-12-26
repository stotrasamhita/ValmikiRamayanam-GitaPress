from al import *
SY=lambda s:len(re.findall(r'[अ-औॠॡ]|[क-हळ](?!्)',s))
VMAT=dict(zip('आइईउऊऋएऐओऔ','ािीुूृेैोौ')); VMAT['अ']=''
def halves(R,k,isgp):
    o=[]
    for (kk,s),L in sorted(rd(R).items()):
        if kk!=k: continue
        for v,parts,f in L:
            four=len(parts) in(4,6) and isgp or len(parts)==4
            P=[(parts[i],parts[i+1]) for i in range(0,len(parts),2)] if four else [(p,) for p in parts]
            for p in P: o.append((f'{k}-{s}',v,f,p,' '.join(x[0] for x in p)))
    return o
def kanda(k):
    A,B=halves(GP,k,1),halves(VR,k,0); na,nb=[norm(x[4]) for x in A],[norm(x[4]) for x in B]
    out=[]; C=collections.Counter()
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,na,nb,autojunk=False).get_opcodes():
        if op=='equal': C['same']+=i2-i1; continue
        used=set(); 
        for i in range(i1,i2):
            ta=set(zip(na[i],na[i][1:],na[i][2:])); c=[]
            for j in range(j1,j2):
                if j in used: continue
                tb=set(zip(nb[j],nb[j][1:],nb[j][2:])); q=2*len(ta&tb)/(len(ta)+len(tb) or 1)
                if q>.3: c.append((q,j))
            r=max(((difflib.SequenceMatcher(None,na[i],nb[j],autojunk=False).ratio(),j) for q,j in sorted(c)[-4:]),default=(0,0))
            if r[0]>.75: used.add(r[1]); C['diff']+=1; out.append((A[i],B[r[1]],r[0],na[i],nb[r[1]]))
            else: C['only GP']+=1
        C['only VR']+=j2-j1-len(used)
    return k,C,out
if __name__=='__main__':
    T=collections.Counter(); D=[]
    with ProcessPoolExecutor(3) as e:
        for k,C,o in e.map(kanda,range(1,8)): print(k,dict(C)); T+=C; D+=o
    print(T); pickle.dump(D,open('d.pkl','wb'))
    def ed(a,b): return sum(max(i2-i1,j2-j1) for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if t!='equal')
    H=collections.Counter(min(ed(x[3],x[4]),12) for x in D); print(sorted(H.items()))
