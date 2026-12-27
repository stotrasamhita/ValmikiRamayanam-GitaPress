from vrrows import *; from gpsel import MIS,DBT; import json,os
sys.path.insert(0,'.'); from loc import page
conv=pickle.load(open('/tmp/claude-0/s/862778866774/scratchpad/work/r1/conv.pkl','rb')); vr=pickle.load(open('/tmp/claude-0/s/862778866774/scratchpad/work/r1/vr.pkl','rb'))
KN=['','Bāla','Ayodhyā','Araṇya','Kiṣkindhā','Sundara','Yuddha','Uttara']
FIX={('7-56-2','निक्षिप्तदेहौ काकुत्स्य'):('काकुत्स्य','काकुत्स्थ'),('7-63-27','गहीत्वा तं'):('गहीत्वा','गृहीत्वा'),('7-7-54','अभिप्रहारैर्द्विविधा विभिन्नाः'):('अभिप्रहारैर्द्विविधा','असिप्रहारैर्द्विविधा'),
 ('5-8-5','यशस्विनामग्ऱ्यमुदामिवालयम्'):('यशस्विनामग्ऱ्यमुदामिवालयम्','यशस्विनामग्र्यमुदामिवालयम्'),('7-25-35','धर्मामाचरत्'):('धर्मामाचरत्','धर्ममाचरत्')}
DROP={('2-30-38','मा'),('7-43-6','कैकयीं')}
SEC=['Gita Press: conversion','Gita Press: misprints','Gita Press: doubtful','ValmikiRamayanam: slips']
rows=[]; C={}
def lines(R,f):
    if (R,f) not in C: C[R,f]=open(R+'/'+f,encoding='utf8').read().split('\n')
    return C[R,f]
def spans(l,c): 
    b=re.sub(r'\s*%.*','',l); return [m.start() for m in re.finditer(r'(?:^|(?<=[ {\-]))'+re.escape(c)+r'(?=$|[ }\-])',b)]
def add(sec,R,repo,f,n,v,c,p,cat,rule,note,pg=None):
    l=lines(R,f)[n-1]; s=spans(l,c); assert s,(v,c,l)
    if len(s)>1: print('twice',v,c)
    occ=0;i=l.find(c)
    while i!=s[0]: occ+=1; i=l.find(c,i+1)
    r=dict(id=f'V{len(rows)+1:04d}',round='VR1',category=cat,rule=rule,section=SEC[sec],file=f'{repo}/{f}',line=n,occ=occ,current=c,proposed=p,context=l,note=note,chap=f'{v[0]} {KN[int(v[0])]} · {v}')
    if pg: r['page']=pg
    rows.append(r)
mtx={k:''.join(x) for k,x in MT.items()}
def says(k,nl): 
    q=nl; return None
KNOTE={'order':'Vowel sign out of order in the conversion; the print is right.','ṝ':'The print has long ॄ; our import shortened it.','anusvāra':'The print has the anusvāra; the decoder drops it on र्ि.','candrabindu':'Candrabindu put in its usual place; it is drawn over the ल्ल in the print.','other':'The print is right; lost in the conversion.'}
hv={}
for a,b,r,na,nb in D: hv.setdefault(a[1],[]).append((a,b,na,nb))
def key_(v): return [int(re.sub(r'\D.*','',x)) for x in v.split('-')]
for f,n,v,c,p,k in sorted(set(conv),key=lambda w:(key_(w[2]),w[1],w[3])): add(0,GP,'ValmikiRamayanam-GitaPress',f,n,v,c,p,'style-mechanical','conversion',KNOTE[k],page(int(v[0]),lines(GP,f)[n-1].split('}')[0]))
by={}
from conv import LL
for f,n,v,t in LL: by.setdefault(v,[]).append((f,n,t))
def witness(v,c,p):
    o=[]
    for a,b,na,nb in hv.get(v,[]):
        if c.split()[0] in a[4]:
            m=mt(int(v[0]),na,nb); P=norm(a[4].replace(c,p))
            q=norm(c); w=norm(p)
            if norm(p) in nb: o.append('ValmikiRamayanam')
            if m and any(norm(p)[max(0,i-1):] in m for i in(0,)): o.append('the critical edition (Tokunaga)')
            return o
    return o
skip={('7-88-20','निशम्यच')}
for sec,src,cat,rule in((1,MIS,'word','misprint'),(2,DBT,'word','doubtful')):
    for l in sorted(src.split('\n'),key=lambda l:key_(l.split('|')[0])):
        v,c,p,nt=l.split('|')
        if (v,c) in skip: continue
        if v=='2-52-11': c,p='बध्वा','बद्ध्वा'
        if v=='1-1-39': c,p='ते','गते'
        h=[(f,n) for f,n,t in by[v] if spans('{'+t+'}',c)]; assert len(h)==1,(v,c,h)
        w=witness(v,c,p); note=('Printed so. ' if sec==1 else 'Printed so; it may be meant. ')+(nt[0].upper()+nt[1:]+'. ' if nt else '')+('Reads as proposed: '+' and '.join(w)+'.' if w else 'Proposed from the sense.')
        add(sec,GP,'ValmikiRamayanam-GitaPress',*h[0],v,c,p,cat,rule,note,page(int(v[0]),lines(GP,h[0][0])[h[0][1]-1].split('}')[0]))
for f,n,v,c,p,l in sorted(vr,key=lambda r:(key_(r[2]) if r[2]!='?' else [0],r[1],r[3])):
    if (v,c) in DROP: continue
    c,p=FIX.get((v,c),(c,p)); add(3,VR,'ValmikiRamayanam',f,n,v,c,p,'style-mechanical','slip','The Gita Press text reads as proposed.' if 'ॄ' not in p and 'शृण्वन्तु'!=p else 'ॄ typed as ऽ.' if 'ऽ' in c else 'शृ typed as श्रृ.')
print(collections.Counter(r['section'] for r in rows),[ (r['chap'],r['note']) for r in rows if 'from the sense' in r['note']])
print([r['note'] for r in rows if r['rule']=='misprint'][:5]); print('nopage',[r['chap'] for r in rows if 'GitaPress' in r['file'] and not r.get('page')])
O_='/tmp/claude-0/s/862778866774/scratchpad/work/r1/page'; os.makedirs(O_,exist_ok=True)
json.dump({'title':'Vālmīki Rāmāyaṇa: proofreading round 1','rounds':[{'round':'VR1','label':'VR1','title':'Gita Press text against ValmikiRamayanam. Conversion rows and slips can be accepted together: pick the section, then use the button for all shown. Nothing changes in the texts until the round is applied.','rows':rows}]},open(O_+'/edits.json','w'),ensure_ascii=False,indent=0)
# variants: everything else among the small differences
done={(r['chap'].split(' · ')[1],r['current']) for r in rows}; dv={d[0] for d in done}
V=[]
for x in K:
    for g,o in x['w']:
        if triv(g,o) or (x['a'][1],o) in done or (x['a'][1],g) in done or any(a==x['a'][1] and (c in g or c in o) and c for a,c in done): continue
        V.append((x['a'][1],g or '-',o or '-',{'GP':'as Gita Press','VR':'as ValmikiRamayanam'}.get(x['mt'],'')))
open(O_+'/../variants.tsv','w').write('# verse\tGita Press\tValmikiRamayanam\tcritical edition (Tokunaga)\n'+''.join('\t'.join(v)+'\n' for v in V)); print('variants',len(V),collections.Counter(v[3] for v in V))
