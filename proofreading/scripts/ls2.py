from vote import *
K=pickle.load(open('k.pkl','rb'))
def triv(g,v):
    f=lambda s:re.sub(r'ञ्छ','न्श',re.sub(r'ञ्श','न्श',re.sub(r'द्(?=$|[ ]|[^\u0900-\u097f])','त्',s)))
    a,b=norm(f(g+' ')),norm(f(v+' '))
    a,b=[re.sub(r'ँल्ल|ल्लँ|ंल्ल|ल्लोँ','न्ल',re.sub(r'िर्च्छ','र्च्छि',s.replace('ॄ','ृ').replace('ँ','').replace('ऽ',''))) for s in(a,b)]
    return a.replace('द्','त्')==b.replace('द्','त्') or re.sub(r'तथा|तदा','T',g)==re.sub(r'तथा|तदा','T',v) and False
if __name__=='__main__':
    k,lo,hi=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
    L=[x for x in K if x['a'][0][0]==k]; L=[(x,[p for p in x['w'] if not triv(*p)]) for x in L]; L=[z for z in L if z[1]]
    print(len(L))
    for x,w in L[lo:hi]: print(x['a'][1][2:],'; '.join(f'{g or "∅"}>{v or "∅"}' for g,v in w),{'GP':'G','VR':'V','none':'-','mixed':'m','x':'x'}[x['mt']]+(f" {x['sg']}/{x['sv']}" if x['sg']!=x['sv'] else ''))
