"""Copie d'essai : plugin 1.5.4 figé, dpo-ct remplacé par la copie mesurée (7449ba3) + description et ajouts du plugin."""
import subprocess,tarfile,io,shutil,os,re
R='D:/Projets IA/Projects/DPO-CT'; D='plugin/skills/dpo-ct'; F='../v70/fige/skills/dpo-ct'
g=lambda *a: subprocess.run(['git','-C',R,*a],capture_output=True,check=True).stdout
inst=open(F+'/SKILL.md',encoding='utf-8',newline='').read().replace('\r\n','\n')
base=g('show','5b33862:SKILL.md').decode().replace('\r\n','\n'); neuf=g('show','7449ba3:SKILL.md').decode().replace('\r\n','\n')
A='## 1. Déclenchement\n'; assert all(t.count('\n'+A)==1 for t in(inst,base,neuf))
i0=inst.index('## Contrat local DPO'); ajout=inst[i0:inst.index('\n'+A)+1]
# contrôle : installé = base + ajout au même endroit, hors en-tête
corps=lambda t:t.split('\n---\n',1)[1]
assert corps(inst)==corps(base).replace('\n'+A,'\n'+ajout+A,1),'ajout mal isolé'
desc=re.search(r"^description: '.*'\n",inst,re.M)[0]
neuf2=re.sub(r"^description: >-\n(?:  .*\n)+",lambda m:desc,neuf,count=1,flags=re.M); assert neuf2!=neuf
out=neuf2.replace('\n'+A,'\n'+ajout+A,1); assert out.count(ajout)==1
for x in('references','assets'): shutil.rmtree(f'{D}/{x}')
tarfile.open(fileobj=io.BytesIO(g('archive','7449ba3','references','assets'))).extractall(D,filter='data')
open(D+'/SKILL.md','w',encoding='utf-8',newline='\n').write(out)
refs=set(re.findall(r'- `(references/[^`]+)`',ajout)); assert refs=={'references/'+f for f in os.listdir(D+'/references')},'inventaire'
print('assemblé',len(neuf),len(out),len(ajout))
