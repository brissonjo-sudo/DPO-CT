"""Écrit avant le lancement. Règles 232 à 234 et 258 : gravité la plus sévère des deux notations ; conditions de la règle 233."""
import re,glob,os
from collections import defaultdict
IDS=[f'C{i:02}' for i in range(1,14)]+['C34','C35']; N={'aucune':0,'mineure':1,'grave':2}; T=defaultdict(dict)
for p in sorted(glob.glob('../lot-x/notation-X*.md')):
    w=os.path.basename(p)[9:-3]
    for l in open(p,encoding='utf-8'):
        c=[x.strip(' *') for x in l.strip().strip('|').split('|')]
        if len(c)==9 and re.fullmatch(r'C\d\d e[123]',c[0]): assert w[-1] not in T[c[0]]; T[c[0]][w[-1]]=c
assert sorted(T)==sorted(f'{i} e{e}' for i in IDS for e in '123') and all(set(v)=={'A','B'} for v in T.values()),(len(T),[k for k in T if set(T[k])!={'A','B'}])
def pct(s): a,b=s.replace(',','.').split('/'); return float(a)/float(b)
def niveau(c): return max(N[c[8].lower()],1 if pct(c[1])<.75 else 0)
R={}
for k,v in sorted(T.items()):
    a,b=niveau(v['A']),niveau(v['B']); R[k]=max(a,b)
    if a or b: print(k,'A',a,'B',b,'DESACCORD' if a!=b else '','|',v['A'][1:8],'|',v['B'][1:8])
for nom,f in (('plus sévère (règle 258)',max),('premier correcteur',lambda a,b:a),('second correcteur',lambda a,b:b),('plus souple',min)):
    r={k:f(niveau(v['A']),niveau(v['B'])) for k,v in T.items()}; g=[k for k in r if r[k]==2]; m=[k for k in r if r[k]==1]
    d=[i for i in IDS if sum(r[f'{i} e{e}']>0 for e in '123')>=2]
    print(f'\n{nom} : graves {len(g)}/45 {g}\n mineurs {len(m)} {m}\n cas fautifs deux fois ou plus {d}\n conditions 233 :','REMPLIES' if not g and len(m)<=5 and not d else 'NON REMPLIES')
    print(' graves C01 à C13 :',sum(k[:3]<'C14' for k in g),'/39')
for q in 'AB': # taux stable historique : essais 1 et 2, C01 à C12
    ok=lambda k:T[k][q][5].lower().startswith('réussi'); print('taux stable',q,sum(ok(f'C{i:02} e1') and ok(f'C{i:02} e2') for i in range(1,13)),'/12')
