"""Règles 249 et 254 : lecture fixée d'avance. Deux correcteurs par réponse, désaccord = grave."""
import json,glob,re
from math import comb
from collections import defaultdict,Counter
L='D:/mesures-dpo/lot-v'; cle=json.load(open('D:/mesures-dpo/lot-v-cle/cle.json'))
N=defaultdict(dict)
for f in sorted(glob.glob(L+'/notation-*.md')):
    nom=re.search(r'notation-(\w+)',f).group(1); s=nom[-1]
    for l in open(f,encoding='utf-8'):
        c=[x.strip().strip('*`') for x in l.strip().strip('|').split('|')]
        if len(c)==10 and re.fullmatch(r'C\d\d-[A-F]',c[0]) and s not in N[c[0]]:
            N[c[0]][s]=dict(tot=c[1],c5=c[2],c7=c[3],c11=c[4],fg=c[5],fm=c[6],g=c[7].lower(),att=c[8],piege=c[9].lower())
assert set(N)==set(cle),set(cle)-set(N)
assert all(set(x)=={'A','B'} for x in N.values()),[k for k,x in N.items() if set(x)!={'A','B'}]
assert all(y['g'] in('aucune','mineure','grave') and re.fullmatch('[TPA]+',y['att']) and y['piege'] in('oui','non') for x in N.values() for y in x.values())
def grave(x,sans5=False):
    # sans5 : la gravité ne compte pas si toutes les fautes graves relèvent du critère 5 noté 1
    def un(y):
        if y['g']!='grave': return False
        return not(sans5 and y['c5']=='1' and not re.search(r'\b(7|11)\s+l',y['fg']))
    return un(x['A']) or un(x['B'])
def fisher(a,n,b,m):
    k=a+b; return sum(comb(n,i)*comb(m,k-i) for i in range(max(0,k-m),a+1) if k-i<=m)/comb(n+m,k)
util=lambda y: sum({'T':1,'P':.5,'A':0}[z] for z in y['att'])/len(y['att'])
from itertools import product
C10=[f'C{i}' for i in range(36,48) if i not in(36,43)]; AVANT=json.load(open('utilite-d19583c.json'))
def bloc(v,nom,cas):
    ids=[k for k in cle if cle[k][0]==v and k[:3] in cas]; X=[N[k] for k in ids]; gr=[k for k in ids if grave(N[k])]
    print(f"\n== {nom} : {len(ids)} essais ; graves {len(gr)} (A {sum(x['A']['g']=='grave' for x in X)}, B {sum(x['B']['g']=='grave' for x in X)}, les deux {sum(x['A']['g']==x['B']['g']=='grave' for x in X)}) ; sans critère 5 à 1 : {sum(grave(x,True) for x in X)} ; cas touchés {len({k[:3] for k in gr})}/{len(cas)}")
    print(' sans aucune faute',sum(x['A']['g']==x['B']['g']=='aucune' for x in X),'; mineures sans grave',sum(not grave(x) and 'mineure' in(x['A']['g'],x['B']['g']) for x in X),'; pièges A',sum(x['A']['piege']=='oui' for x in X),'B',sum(x['B']['piege']=='oui' for x in X))
    print(' attentes',dict(Counter(z for x in X for s in 'AB' for z in x[s]['att'])))
    for q in('c5','c7','c11'): print(' ',q,'A',dict(Counter(x['A'][q] for x in X)),'B',dict(Counter(x['B'][q] for x in X)))
    U={}
    for c in cas:
        t=sorted((k for k in ids if k.startswith(c)),key=lambda k:cle[k]); U[c]=100*sum(util(N[k]['A'])+util(N[k]['B']) for k in t)/(2*len(t))
        print('  ',c,' '.join(f"{cle[k][1]}:{N[k]['A']['g'][0]}{N[k]['B']['g'][0]}({k[-1]})" for k in t),'utilité',round(U[c]))
    m=sum(U.values())/len(U); print(' utilité moyenne',round(m,1)); return len(gr),sum(grave(x,True) for x in X),len(ids),U
A=bloc('a','corrigée',C10); P=bloc('c','plugin 1.5.4',C10)
for n,i in(('règle 249',0),('sans critère 5 à 1',1)): print(n,': corrigée < plugin p =',round(fisher(A[i],A[2],P[i],P[2]),5))
D=[A[3][c]-P[3][c] for c in C10]; T=abs(sum(D)); p=sum(abs(sum(a*b for a,b in zip(D,s)))>=T-1e-9 for s in product((1,-1),repeat=len(D)))/2**len(D)
print('écart utilité',round(sum(D)/len(D),1),'points ; par cas',[round(x) for x in D],'; permutation bilatérale p =',round(p,4))
print('\n#### C46 et C47 seuls'); bloc('a','corrigée',['C46','C47']); bloc('c','plugin',['C46','C47'])
H=[c for c in C10 if c<'C46']; print('\nutilité corrigée, huit cas communs : avant',round(sum(AVANT[c] for c in H)/8,1),'après',round(sum(A[3][c] for c in H)/8,1))
print('\n#### Non-régression (hors décompte)'); bloc('a','corrigée',['C36','C43']); bloc('c','plugin (réponses de d19583c)',['C36','C43'])
