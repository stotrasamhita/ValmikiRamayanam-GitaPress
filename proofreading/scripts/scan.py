from al import *
c=collections.defaultdict(list)
P={'ऽ for ॄ':r'तऽ(?=[नणरः\s}])','double virama':r'््|्‍्','double sign':r'([ािीुूृेैोौ])\1','sign order':r'[ािीुूृेैोौ]्|्[ािीुूृेैोौ]|िर्च्छ','श्रृ':r'श्रृ','foreign letter':r'[ऱॆऴऩॊ]','दृश for द्दश':r'दृशग्री'}
for f in sorted(glob.glob(VR+'/TeX/*/*.tex')):
    for n,l in enumerate(open(f,encoding='utf8'),1):
        if not l.startswith('{'): continue
        t=re.sub(r'%.*','',l)
        for w in t.strip().strip('{}').split():
            for k,p in P.items():
                if re.search(p,w): c[k].append((f[len(VR)+1:],n,w))
for k,v in c.items(): print(k,len(v),[x[2] for x in v][:14])
pickle.dump(dict(c),open('scan.pkl','wb'))
