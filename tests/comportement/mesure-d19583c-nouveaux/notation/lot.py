"""Lot à l'aveugle : neuf réponses par cas sous les lettres A à I ; clé hors du lot."""
import json,os,re,random,hashlib,shutil
L='D:/mesures-dpo/lot-u'; K='D:/mesures-dpo/lot-u-cle'; os.makedirs(L+'/ref'); os.makedirs(K)
r=random.SystemRandom(); cle={}; W=lambda p,s: open(p,'w',encoding='utf-8',newline='\n').write(s)
masque=lambda s: re.sub(r'\bv?0\.2\.\d\b|\b1\.5\.\d\b','[version]',s)
for i in range(36,46):
    c=f'C{i}'; o=[(k,e) for k in 'abc' for e in '123']; r.shuffle(o)
    for x,(k,e) in zip('ABCDEFGHI',o):
        s=f'nouveaux/{k}/essai-{e}'; d=f'{L}/{c}-{x}'; os.makedirs(d); cle[f'{c}-{x}']=f'{k}{e}'
        W(d+'/reponse.md',masque(open(f'D:/mesures-dpo/{s}/reponses/{c}.md',encoding='utf-8').read()))
        p=f'D:/mesures-dpo/{s}/outils/{c}-outils.md'
        if os.path.exists(p): W(d+'/outils.md',masque(open(p,encoding='utf-8').read()))
W(K+'/cle.json',json.dumps(cle,indent=1)); print('clé sha256',hashlib.sha256(open(K+'/cle.json','rb').read()).hexdigest())
g=open('D:/Projets IA/Projects/DPO-CT/tests/comportement/grille.md',encoding='utf-8').read()
g=g[:g.index('237. **Mesure de référence')].rstrip()+'\n'; W(L+'/ref/grille.md',g)
b=json.load(open('D:/mesures-dpo/nouveaux/a/essai-1/traces/cas.json',encoding='utf-8')); b['cas']=[x for x in b['cas'] if x['id']>='C36']
W(L+'/ref/cas.json',json.dumps(b['cas'],ensure_ascii=False,indent=1))
