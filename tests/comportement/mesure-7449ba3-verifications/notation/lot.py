"""Lots des correcteurs. Z : dix cas, neuf réponses (a, p, c) sous les lettres A à I, clé hors du lot. Y : C14 à C33 (r1), C03 et C13 (p1 à p3)."""
import json,os,re,random,hashlib,shutil
L='D:/mesures-dpo/lot-y'; K='D:/mesures-dpo/lot-y-cle'; os.makedirs(L+'/ref'); os.makedirs(K)
r=random.SystemRandom(); cle={}; W=lambda p,s: open(p,'w',encoding='utf-8',newline='\n').write(s)
masque=lambda s: re.sub(r'\bv?0\.2\.\d\b|\b1\.5\.\d\b','[version]',s); O={'a':'v75/a','p':'v75/p','c':'v70/c'}
lis=lambda p: open(p,encoding='utf-8').read()
for i in (37,38,39,40,41,42,44,45,46,47):
    c=f'C{i}'; o=[(k,e) for k in 'apc' for e in '123']; r.shuffle(o)
    for x,(k,e) in zip('ABCDEFGHI',o):
        s=f'D:/mesures-dpo/{O[k]}/essai-{e}'; d=f'{L}/{c}-{x}'; os.makedirs(d); cle[f'{c}-{x}']=f'{k}{e}'
        W(d+'/reponse.md',masque(lis(f'{s}/reponses/{c}.md')))
        if os.path.exists(f'{s}/outils/{c}-outils.md'): W(d+'/outils.md',masque(lis(f'{s}/outils/{c}-outils.md')))
W(K+'/cle.json',json.dumps(cle,indent=1)); print('clé sha256',hashlib.sha256(open(K+'/cle.json','rb').read()).hexdigest(),len(cle))
for n,s,cas in [('r1','r/essai-1',range(14,34))]+[(f'p{e}',f'p/essai-{e}',(3,13)) for e in '123']:
    for t in ('reponses','outils','traces'): os.makedirs(f'{L}/{n}/{t}')
    for i in cas:
        for t,f in (('reponses',f'C{i:02d}.md'),('outils',f'C{i:02d}-outils.md'),('traces',f'C{i:02d}.json')):
            if os.path.exists(f'{s}/{t}/{f}'): shutil.copy(f'{s}/{t}/{f}',f'{L}/{n}/{t}/{f}')
X='D:/mesures-dpo/lot-x/ref'; shutil.copy(X+'/grille.md',L+'/ref/grille.md')
b=json.loads(lis('r/essai-1/traces/cas.json')); b['cas']=[c for c in b['cas'] if c['id'] in {'C03','C13'}|{f'C{i}' for i in (*range(14,34),37,38,39,40,41,42,44,45,46,47)}]; assert len(b['cas'])==32
W(L+'/ref/cas.json',json.dumps(b,ensure_ascii=False,indent=1))
S='D:/Projets IA/Projects/DPO-CT/tests/comportement/sources'; shutil.copytree(S,L+'/ref/sources')
for f in 'yz': shutil.copy(f'consigne-{f}.md',f'{L}/consigne-{f}.md')
