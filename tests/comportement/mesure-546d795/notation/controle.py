import json,glob,os,subprocess,filecmp,sys
from collections import Counter
sha=sys.argv[1]; v=Counter(); n=0; ko=0
repo='D:/Projets IA/Projects/DPO-CT'
git=lambda p: subprocess.run(['git','-C',repo,'show',f'{sha}:{p}'],capture_output=True,check=True).stdout
bank=git('tests/comportement/cas.json'); cas={c['id']:c for c in json.loads(bank)['cas']}
src={c['source_fichier']:git(c['source_fichier']) for c in cas.values() if c.get('source_fichier')}
ref='D:/mesures-dpo/tmp-546d795'
def same(a,b):
    c=filecmp.dircmp(a,b)
    return not(c.left_only or c.right_only or c.diff_files) and all(same(f'{a}/{d}',f'{b}/{d}') for d in c.common_dirs)
def bad(*a):
    global ko; ko+=1; print(*a)
vus=Counter()
for d in sorted(glob.glob('tranche-*/essai-*')):
    if open(d+'/traces/cas.json','rb').read()!=bank: bad('BANQUE DIFF',d)
    for f in sorted(glob.glob(d+'/traces/C[0-9][0-9].json')):
        j=json.load(open(f,encoding='utf-8')); i=j['initialisation']; c=j['cas']; n+=1; vus[c]+=1
        v[(i['model'],i['claude_code_version'])]+=1
        if j['resultat']['subtype']!='success' or j['resultat']['is_error'] or i['mcp_servers']: bad('ANOMALIE',d,c)
        for a in j['appels']:
            if a.get('erreur'): bad('erreur outil',d,c,a['outil'],str(a['entree'])[:130])
        if os.path.getsize(f'{d}/traces/{c}-stderr.txt'): bad('STDERR',d,c)
        if not os.path.getsize(f'{d}/reponses/{c}.md'): bad('REPONSE VIDE',d,c)
        if open(f'{d}/runs/{c}/skill/SKILL.md','rb').read()!=open(f'{ref}/SKILL.md','rb').read(): bad('SKILL DIFF',d,c)
        for q in ('references','assets'):
            if not same(f'{d}/runs/{c}/skill/{q}',f'{ref}/{q}'): bad('SKILL DIFF',d,c,q)
        s=cas[c].get('source_fichier')
        if s:
            if open(f'{d}/runs/{c}/sources/{os.path.basename(s)}','rb').read()!=src[s]: bad('SOURCE DIFF',d,c)
            if not any(a['outil']=='Read' and 'sources' in str(a['entree']) for a in j['appels']): bad('SOURCE NON LUE',d,c)
        if cas[c]['sources']=='aucune' and any(a['outil'] not in('Read','Glob','Grep') for a in j['appels']): bad('OUTIL INTERDIT',d,c)
print(n,'sessions',dict(v),'cas à 3 essais',sum(x==3 for x in vus.values()),'anomalies',ko)
