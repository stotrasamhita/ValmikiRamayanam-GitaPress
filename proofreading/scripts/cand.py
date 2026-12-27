from vote import *
O=pickle.load(open('o.pkl','rb'))
def spaced(x):  # VR line with its words taken apart
    b=x['b'][4]; return len(b.split())>len(x['a'][4].split())+1 or bool(re.search(r'(?:ः|म्|त्) [अ-औ]|ामः च',b)) and x['a'][0][0]=='2'
MK=re.compile('ॄ')
def fold(s): return s.replace('ॄ','ृ').replace('एे','ऐ').replace('र्छ','र्च्छ').replace('च्छि्र','च्छ्रि')
if __name__=='__main__':
    n=collections.Counter(); K=[]
    for x in O:
        if spaced(x): n['spaced']+=1; continue
        def fx(s): s=re.sub(r'([ािीुूृेैोौ])्([क-ह])',r'्\2\1',s.replace('एे','ऐ')); return norm(s).replace('ॄ','ृ').replace('र्छ','र्च्छ')
        if fx(x['a'][4])==fx(x['b'][4]): n['conversion/spelling only']+=1; continue
        n[x['a'][0][0] in '27',x['mt']]+=1; K.append(x)
    print(n,len(K)); pickle.dump(K,open('k.pkl','wb'))
    print('### kandas 1,3,4,5,6')
    for x in K:
        if x['a'][0][0] not in '27': print(x['a'][1],' ; '.join(f'{g or "∅"} > {v or "∅"}' for g,v in x['w']),{'GP':'G','VR':'V','none':'-','mixed':'m','x':'x'}[x['mt']],f"{x['sg']}/{x['sv']}" if x['sg']!=x['sv'] else '')
