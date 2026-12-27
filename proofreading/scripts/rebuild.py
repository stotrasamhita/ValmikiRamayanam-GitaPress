import json,re,glob,sys
G='ValmikiRamayanam-GitaPress/'; VR='/home/user/stotrasamhita/valmikiramayanam/'; import os
rs=json.load(open('proofreading/round-VR1.json')); old=[r for r in rs if r['section']=='Gita Press: conversion']
keep=[r for r in rs if r not in old]; page={}
for r in old: page.setdefault(r['chap'].split('· ')[1],r.get('page'))
K=['','Bāla','Ayodhyā','Araṇya','Kiṣkindhā','Sundara','Yuddha','Uttara']
short='Printed so, with short ृ; the sense wants ॄ, which the print has elsewhere.'
NEW=[('2-18-14','मातृणां','मातॄणां',short),('2-115-8','मातृः','मातॄः',short),('6-36-20','मध्यमेऽस्थापयद','मध्यमेऽस्थापयद्','Printed so: the last line of the page has lost the marks below the letters.'),
('6-36-20','गल्मेबहभिः','गुल्मे बहुभिः','Printed so: the last line of the page has lost the marks below the letters.'),
('6-92-43','भु्ङ्क्ते','भुङ्क्ते','Printed so: a stray virāma under भु.'),('7-88-23','भर्तृन्','भर्तॄन्',short),('7-91-24','मातृस्तथा','मातॄस्तथा',short),
('1-46','षट्चत्वारिशंः','षट्चत्वारिंशः','Printed so, in the closing line of the sarga.')]
page.update({'6-36-20':151,'6-92-43':427,'1-46':200}); add=[]
for i,(v,c,p,n) in enumerate(NEW):
    h=[]
    for f in glob.glob(f'TeX/{v[0]}-*/*.tex'):
        L=open(f,encoding='utf8').read().split('\n')
        for k,l in enumerate(L,1):
            if c in re.sub('%.*','',l):
                m=next((m[1] for y in L[k-1:k+6] for m in [re.search(r'%(\S+)',y)] if m),'')
                if m==v or v=='1-46': h.append((f,k,l))
    assert len(h)==1,(v,c,h); f,k,l=h[0]; assert l.count(c)==1
    r=dict(id=f'V{631+i:04d}',round='VR1',category='word',rule='misprint',section='Gita Press: misprints',file=G+f,line=k,occ=0,current=c,proposed=p,context=l,note=n,chap=f'{v[0]} {K[int(v[0])]} · {v}')
    if page.get(v): r['page']=page[v]
    add.append(r)
for r in keep:
    p=r['file'][len(G):] if r['file'].startswith(G) else VR+r['file'].split('/',1)[1]
    l=open(p,encoding='utf8').read().split('\n')[r['line']-1]
    assert r['current'] in l,(r['id'],l)
    if l!=r['context']: print('context',r['id'],r['chap'],'now',l); r['context']=l
key=lambda r:[int(x) for x in re.findall(r'\d+',r['chap'].split('· ')[1])]
S=['Gita Press: misprints','Gita Press: doubtful','ValmikiRamayanam: slips']
gp=sorted([r for r in keep if r['section']==S[0]]+add,key=key)
out=gp+[r for r in keep if r['section']==S[1]]+[r for r in keep if r['section']==S[2]]
from collections import Counter; print(len(out),Counter(r['section'] for r in out),len({r['id'] for r in out}))
print([(r['id'],r.get('page')) for r in add]); print([ (r['id'],r['note']) for r in out if r['id'] in('V0234','V0280','V0279')])
open('proofreading/round-VR1.json','w',encoding='utf8').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in out)+'\n]\n')
P='/tmp/claude-0/s/862778866774/scratchpad/work/r1/page/edits.json'; d=json.load(open(P)); R=d['rounds'][0]; k=next(k for k in R if isinstance(R[k],list)); print(k)
R[k]=out; R['title']='Gita Press text against ValmikiRamayanam. The conversion rows are gone: the decoder is fixed and the text re-made. Slips can be accepted together: pick the section, then use the button for all shown. Nothing changes in the texts until the round is applied.'
json.dump(d,open(P,'w'),ensure_ascii=False)
