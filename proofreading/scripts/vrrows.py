from vote import *; from vrsel import S; from ls2 import triv
K=pickle.load(open('k.pkl','rb'))
H={'क':'ङ','ख':'ङ','ग':'ङ','घ':'ङ','च':'ञ','छ':'ञ','ज':'ञ','झ':'ञ','ट':'ण','ठ':'ण','ड':'ण','ढ':'ण','त':'न','थ':'न','द':'न','ध':'न','न':'न','प':'म','फ':'म','ब':'म','भ':'म'}
nas=lambda s:re.sub(r'ं([क-नप-भ])',lambda m:H.get(m[1],'ं')+('्' if m[1] in H else '')+m[1],s)
from conv import ofw
CV={(w[2],w[3]):w[4] for w in pickle.load(open('conv.pkl','rb'))}
R=[];used=set()
want=[(s.split('|')+[None])[:2] for s in S]
for v,sub in want:
    n=0
    for x in O if 0 else pickle.load(open('o.pkl','rb')) if 0 else K:
        if x['a'][1]!=v: continue
        for g,o in x['w']:
            if not o or not g: continue
            if sub and sub not in o: continue
            if not sub and triv(g,o) : continue
            g2=' '.join(CV.get((v,w),ofw(w)) for w in g.split())
            # drop words that agree at either end of a phrase
            line=next(p for p in x['b'][3] if o in p[0]) if any(o in p[0] for p in x['b'][3]) else None
            R.append((x['b'][2],line and line[1],v,o,nas(g2),line and line[0])); n+=1
    if n==0: print('NONE',v,sub)
    if n>1: print('MULTI',v,[(r[3],r[4]) for r in R[-n:]])
seen={(r[0],r[1],r[3]) for r in R}
sc=pickle.load(open('scan.pkl','rb'))
FX={'यशस्विनामग्ऱ्यमुदामिवालयम्':'यशस्विनामग्र्यमुदामिवालयम्'}
vno={}
for f in {x[0] for v in sc.values() for x in v}:
    L=open(VR+'/'+f,encoding='utf8').read().split('\n')
    for n,l in enumerate(L): 
        m=next((m for y in L[n:n+6] for m in [re.search(r'%\s*(\d+-\d+-\d+)',y)] if m),None); vno[f,n+1]=(m[1] if m else '?',re.sub(r'\}.*','',l.lstrip('{')))
for k,l in sc.items():
    for f,n,w in l:
        if any(r[0]==f and r[1]==n and w in r[3] for r in R): continue
        p=w.replace('ऽ','ॄ') if k.startswith('ऽ') else w.replace('श्रृ','शृ')
        p=re.sub(r'([ािीुूृेैोौ])\1',r'\1',p).replace('््','्').replace('िर्च्छ','र्च्छि').replace('ॆ','ै').replace('ऱा','रा').replace('ग्ऱ्य','ग्र्य').replace('दृशग्री','द्दशग्री')
        R.append((f,n,vno[f,n][0],w,p,vno[f,n][1]))
if __name__=='__main__':
    print(len(R)); 
    for r in R: print(r[2],r[3],'>',r[4],'' if r[1] and re.search(r'(?:^| )'+re.escape(r[3])+r'(?= |$)',r[5]) else 'LINE?',end=' | ')
    pickle.dump(R,open('vr.pkl','wb'))
