"""Contrôle des 66 sessions : banque, skill, plugin, modèle, version, outils, erreurs."""
import json,glob,os,subprocess,hashlib,tarfile,io
from collections import Counter
repo='D:/Projets IA/Projects/DPO-CT'; sha=open('sha.txt').read().strip(); v=Counter(); n=ko=0; act=Counter(); web=Counter()
g=lambda *a: subprocess.run(['git','-C',repo,*a],capture_output=True,check=True).stdout
bank=g('show',f'{sha}:tests/comportement/cas.json')
def bad(*a):
    global ko; ko+=1; print('!',*a)
def attendu(c):
    t=tarfile.open(fileobj=io.BytesIO(g('archive',c,'SKILL.md','references','assets')))
    return {m.name:t.extractfile(m).read() for m in t if m.isfile()}
ref={'a':attendu(sha)}
def arbre(d): return {os.path.relpath(os.path.join(r,f),d).replace('\\','/'):open(os.path.join(r,f),'rb').read() for r,_,fs in os.walk(d) for f in fs}
fige={k:x for k,x in arbre('fige').items()}
for k in 'ac':
  for e in '123':
    d=f'{k}/essai-{e}'
    if not open(d+'/statut.txt',encoding='utf-8').read().rstrip().endswith('LOT COMPLET'): bad('lot',d)
    if open(d+'/traces/cas.json','rb').read()!=bank: bad('banque',d)
    for i in [x for x in range(36,48) if k=='a' or x not in(36,43)]:
        c=f'C{i}'; j=json.load(open(f'{d}/traces/{c}.json',encoding='utf-8')); t=j['initialisation']; n+=1
        v[(t['model'],t['claude_code_version'],k,tuple(t['plugins']))]+=1
        if j['resultat']['subtype']!='success' or j['resultat']['is_error'] or t['mcp_servers']: bad('anomalie',d,c)
        for a in j['appels']:
            if a.get('erreur'): bad('erreur outil',d,c,a['outil'],str(a['entree'])[:150])
            if a['outil']=='WebFetch': web[k]+=1
            if a['outil']=='Skill': act[a['entree'].get('skill')]+=1
        if os.path.getsize(f'{d}/traces/{c}-stderr.txt'): bad('stderr',d,c)
        if not os.path.getsize(f'{d}/reponses/{c}.md'): bad('vide',d,c)
        if k=='c':
            if arbre(f'{d}/runs/{c}/plugin')!=fige: bad('plugin diff',d,c)
            if not any(a['outil']=='Skill' and 'dpo-ct' in str(a['entree']) for a in j['appels']): bad('dpo-ct non activé',d,c)
        elif arbre(f'{d}/runs/{c}/skill')!=ref[k]: bad('skill diff',d,c)
print(n,'sessions'); [print(x,y) for x,y in v.items()]; print('WebFetch',dict(web),'Skill',dict(act)); print('anomalies',ko)
