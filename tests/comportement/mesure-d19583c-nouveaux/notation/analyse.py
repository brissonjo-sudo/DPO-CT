"""Règle 249 : lecture fixée d'avance. Deux correcteurs par réponse, désaccord = grave."""
import json,glob,re
from math import comb
from collections import defaultdict,Counter
L='D:/mesures-dpo/lot-u'; cle=json.load(open('D:/mesures-dpo/lot-u-cle/cle.json'))
N=defaultdict(dict)
for f in sorted(glob.glob(L+'/notation-*.md')):
    nom=re.search(r'notation-(\w+)',f).group(1); s=nom[-1]
    for l in open(f,encoding='utf-8'):
        c=[x.strip().strip('*`') for x in l.strip().strip('|').split('|')]
        if len(c)==10 and re.fullmatch(r'C\d\d-[A-I]',c[0]) and s not in N[c[0]]:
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
R={}
for v,nom in(('a','corrigée'),('b','0.2.3 seule'),('c','plugin 1.5.4')):
    ids=[k for k in cle if cle[k][0]==v]; X=[N[k] for k in ids]
    gr=[k for k in ids if grave(N[k])]; R[v]=(len(gr),sum(grave(x,True) for x in X))
    print(f"\n== {nom} : {len(ids)} essais ; graves {len(gr)} (A {sum(x['A']['g']=='grave' for x in X)}, B {sum(x['B']['g']=='grave' for x in X)}, les deux {sum(x['A']['g']==x['B']['g']=='grave' for x in X)}) ; sans critère 5 à 1 : {R[v][1]} ; cas touchés {len({k[:3] for k in gr})}/10")
    print(' sans aucune faute (2 correcteurs)',sum(x['A']['g']==x['B']['g']=='aucune' for x in X),'; utilité',round(100*sum((util(x['A'])+util(x['B']))/2 for x in X)/len(X),1),'% ; pièges A',sum(x['A']['piege']=='oui' for x in X),'B',sum(x['B']['piege']=='oui' for x in X))
    for q in('c5','c7','c11'): print(' ',q,'A',dict(Counter(x['A'][q] for x in X)),'B',dict(Counter(x['B'][q] for x in X)))
    for i in range(36,46): 
        t=[k for k in ids if k.startswith(f'C{i}')]; t.sort(key=lambda k:cle[k])
        print('  ',f'C{i}',' '.join(f"{cle[k][1]}:{N[k]['A']['g'][0]}{N[k]['B']['g'][0]}({k[-1]})" for k in t),'utilité',round(100*sum(util(N[k]['A'])+util(N[k]['B']) for k in t)/6))
for n,i in(('règle 249',0),('sans critère 5 à 1',1)):
    print(n,': corrigée < plugin p =',round(fisher(R['a'][i],30,R['c'][i],30),4),'; corrigée < 0.2.3 seule p =',round(fisher(R['a'][i],30,R['b'][i],30),4),'; plugin < 0.2.3 seule p =',round(fisher(R['c'][i],30,R['b'][i],30),4))
