# Contrôle des étiquettes : chaque citation « … » d'une section est cherchée dans la réponse étiquetée, puis dans les autres du même cas.
import re,glob,os,json
def n(s):
    s=s.replace('’',"'").replace('*','').replace('`','').replace('\u00a0',' ').replace('\u202f',' ')
    return re.sub(r'\s+',' ',s).lower()
def rep(lab):
    m=re.match(r'(C\d\d)-([A-I])$',lab)
    if m: return n(open(f'{lab}/reponse.md',encoding='utf-8').read())
    c,e=lab.split(); g=glob.glob(f'{e}/reponses/{c}*'); return n(open(g[0],encoding='utf-8').read())
tot=0
for f in sorted(glob.glob('notation-*.md')):
    s=open(f,encoding='utf-8').read(); z='Z' in f
    pat=r'^#{2,4}[^\n]*?\b(C\d\d-[A-I])\b[^\n]*$' if z else r'^#{2,4}[^\n]*?\b(C\d\d (?:r1|p[123]))\b[^\n]*$'
    ms=list(re.finditer(pat,s,re.M)); labs=[m[1] for m in ms]
    bad=[]
    for i,m in enumerate(ms):
        body=s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)]
        q=[n(x).strip(' .;:,') for x in re.findall(r'«\s*(.+?)\s*»',body,re.S)]
        q=[y for x in q for y in re.split(r'\s*\[?…\]?\s*',x) if len(y)>=25]
        own=rep(m[1]); ok=sum(x in own for x in q)
        cas=m[1][:3]; oth={}
        for l in set(labs):
            if l!=m[1] and l[:3]==cas: oth[l]=sum(x in rep(l) for x in q)
        b=max(oth.items(),key=lambda t:t[1]) if oth else ('',0)
        tot+=1
        if q and b[1]>ok or (q and ok==0): bad.append((m[1],f'{ok}/{len(q)}',b))
    print(f,len(ms),'sections ; suspectes :',bad)
print(tot)
