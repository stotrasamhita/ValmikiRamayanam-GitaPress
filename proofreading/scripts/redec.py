from gl import *
from concurrent.futures import ProcessPoolExecutor
def job(a):
    k,lo,hi=a; r=c2u.PdfReader(glob.glob(f'../pdfs/in/{k}-*.pdf')[0]); o=[]
    for p in range(lo,min(hi,len(r.pages))):
        try: R=list(mulam.placed_runs(c2u,r.pages[p]))
        except Exception as e: o.append((k,p+1,'ERR '+str(e),0)); continue
        for x,y,run in R:
            g=[(f,c) for f,c,z in run if c2u.family(f)=='chanakya']
            n=[c for f,c in g]
            if 'Idieresis' in n:
                # mark: decode with a marker glyph kept: count which र्ि in the line are the dotted ones
                seq=[c for c in n if c in('Idieresis','Igrave')]
                o.append((k,p+1,c2u.decode_run(g),[c=='Idieresis' for c in seq]))
    return o
if __name__=='__main__':
    import pickle,time; t=time.time()
    J=[(k,i,i+40) for k in range(1,8) for i in range(0,900,40)]
    N={k:len(c2u.PdfReader(glob.glob(f'../pdfs/in/{k}-*.pdf')[0]).pages) for k in range(1,8)}; J=[j for j in J if j[1]<N[j[0]]]
    with ProcessPoolExecutor(os.cpu_count()) as e: R=[x for r in e.map(job,J) for x in r]
    pickle.dump(R,open('r1/dot.pkl','wb')); print(len(R),N,time.time()-t); 
    for x in R[:200:9]: print(x)
