import sys; sys.path.insert(0,'/tmp/claude-0/s/862778866774/scratchpad/work/r1')
from loc import *
import chanakya2unicode as c2u, mulam
from norm_ import key
def runs(k,p):
    r=c2u.PdfReader(glob.glob(f'../pdfs/in/{k}-*.pdf')[0]); 
    for x,y,run in mulam.placed_runs(c2u,r.pages[p-1]):
        g=[(f,c) for f,c,z in run if c2u.family(f)=='chanakya']
        if g: yield c2u.decode_run(g),[c for f,c in g]
if __name__=='__main__':
    for k,p,s in [(1,148,'सत्यकीर्'),(3,73,'महर्षि'),(4,228,'चतुर्वि'),(6,527,'लोकान्'),(4,108,'श्रीमा'),(6,272,'मृद्'),(6,299,'मृद्'),(5,66,'यशस्विना'),(1,240,'वाग्भि'),(1,162,'तुटो'),(1,277,'जामद'),(4,136,'मूर्'),(1,111,'एतच्छ्र')]:
        for t,g in runs(k,p):
            if s in t: print(k,p,t,g)
