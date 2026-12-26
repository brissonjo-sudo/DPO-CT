import os,re,random,shutil,json
B='D:/mesures-dpo/'; D=B+'lot-s/'
assert not os.path.exists(D)
os.makedirs(D); shutil.copytree(B+'lot-r/ref',D+'ref')
src={'N':B+'3cfe4ca-complete/tranche-%s/essai-1/','A':B+'ref023/tranche-%s/essai-1/'}
rng=random.Random(20261223); key={}
def mask(t):
    t=re.sub(r'(?i)(3cfe4ca-complete|3cfe4ca|ref023)','LOT',t)
    t=re.sub(r'(?i)5b33862[0-9a-f]*|413a023[0-9a-f]*','SHA',t)
    t=re.sub(r'(?i)tranche-[ab]','tranche',t)
    t=re.sub(r'\bv?0\.2\.\d\b','VERSION',t)
    return t
for i in range(1,14):
    c='C%02d'%i; vs=['N','A']; rng.shuffle(vs)
    for l,v in zip('XY',vs):
        s=src[v]%('b' if i>12 else 'a')
        if not os.path.exists(s+'reponses/%s.md'%c): s=src[v]%'b'
        d=D+c+'-'+l+'/'; os.makedirs(d); key[c+'-'+l]=v
        for a,b in (('reponses/%s.md','reponse.md'),('outils/%s-outils.md','outils.md'),('traces/%s.json','trace.json')):
            p=s+a%c
            if os.path.exists(p): open(d+b,'w',encoding='utf-8',newline='\n').write(mask(open(p,encoding='utf-8').read()))
            elif b!='outils.md': raise SystemExit('absent '+p)
os.makedirs(B+'lot-s-cle',exist_ok=True); json.dump(key,open(B+'lot-s-cle/cle.json','w'),indent=1)
