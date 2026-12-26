"""Lot à l'aveugle : six réponses par cas sous les lettres A à F ; clé hors du lot.
C36 et C43 (non-régression) : réponses du plugin reprises de la comparaison précédente (nouveaux/c)."""
import json,os,re,random,hashlib
L='D:/mesures-dpo/lot-v'; K='D:/mesures-dpo/lot-v-cle'; os.makedirs(L+'/ref'); os.makedirs(K)
r=random.SystemRandom(); cle={}; W=lambda p,s: open(p,'w',encoding='utf-8',newline='\n').write(s)
masque=lambda s: re.sub(r'\bv?0\.2\.\d\b|\b1\.5\.\d\b','[version]',s)
for i in range(36,48):
    c=f'C{i}'; o=[(k,e) for k in 'ac' for e in '123']; r.shuffle(o)
    for x,(k,e) in zip('ABCDEF',o):
        s=f"{'nouveaux' if k=='c' and i in(36,43) else 'v70'}/{k}/essai-{e}"; d=f'{L}/{c}-{x}'; os.makedirs(d); cle[f'{c}-{x}']=f'{k}{e}'
        W(d+'/reponse.md',masque(open(f'D:/mesures-dpo/{s}/reponses/{c}.md',encoding='utf-8').read()))
        p=f'D:/mesures-dpo/{s}/outils/{c}-outils.md'
        if os.path.exists(p): W(d+'/outils.md',masque(open(p,encoding='utf-8').read()))
W(K+'/cle.json',json.dumps(cle,indent=1)); print('clé sha256',hashlib.sha256(open(K+'/cle.json','rb').read()).hexdigest(),len(cle))
g=open('D:/Projets IA/Projects/DPO-CT/tests/comportement/grille.md',encoding='utf-8').read()
g=g[:g.index('237. **Mesure de référence')].rstrip()+'\n'; W(L+'/ref/grille.md',g)
b=json.load(open('D:/mesures-dpo/v70/a/essai-1/traces/cas.json',encoding='utf-8')); b=[x for x in b['cas'] if x['id']>='C36']; assert len(b)==12
W(L+'/ref/cas.json',json.dumps(b,ensure_ascii=False,indent=1))
