from pathlib import Path
from collections import Counter
import csv,json,re,unicodedata,zipfile
root=Path('reprise/APP/data')
def read(p):return json.loads(p.read_text())
def norm(s):return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip()
E={x['id']:x for f in root.glob('exercises/*.json') for x in read(f)}
P={x['id']:x for f in root.glob('programs/*.json') for x in read(f)}
old=set()
with zipfile.ZipFile(next(Path('upload').glob('*.zip'))) as z:
 for k,current in [('exercise',E),('program',P)]:
  historic={x['id'] for x in json.loads(z.read('APP/data/'+k+'-index.json'))}
  assert historic<=current.keys()
  index=read(root/(k+'-index.json'))
  assert len(index)==len(current)==len({x['id'] for x in index})
  main='name' if k=='exercise' else 'title'
  assert all(x[main]==current[x['id']][main] for x in index)
def csvfile(name,header,rows):
 with open('proofs/'+name,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(header);w.writerows(rows)
names=Counter(norm(x['name']) for x in E.values())
motion=[]
for e in E.values():
 r=e.get('review') or {}; m=e.get('motionProfile') or {}
 fields=[k for k in ['startPosition','execution','breathing','fafaTip','corrections'] if not e.get(k)]
 motion.append([e['id'],e['name'],e.get('technicalLevel',''),e['mode'],', '.join(e.get('equipment',[])),r.get('biomechanics','Statut documentaire absent'),r.get('source') or '',e.get('anatomyStatus','Statut anatomique absent'),m.get('kind') or ('Séquence photo' if e['id']=='mv_0099' else 'Guide écrit'),', '.join(fields),names[norm(e['name'])]])
csvfile('CONTROLE_PAR_MOUVEMENT.csv',['Identifiant','Nom','Niveau','Mode','Matériel','Statut documentaire enregistré','Source enregistrée','Statut anatomique','Démonstration','Champs vides','Occurrences du nom normalisé'],motion)
rows=[]
for p in P.values():
 for bi,b in enumerate(p['professionalBlocks'],1):
  for ii,it in enumerate(b['items'],1):
   mid=it.get('variantExerciseId') or it.get('id');e=E.get(mid)
   assert not mid or e, (p['id'],mid)
   dose=str(it.get('reps') or '').strip()
   status='Consigne'
   if e:
    if not dose:status='Cible absente'
    elif e['mode'] in ['time','distance'] and re.fullmatch(r'\d+(?:[–-]\d+)?',dose):status='Unité à examiner'
    else:status='Cible renseignée, pertinence à examiner'
   rows.append([p['id'],p['title'],bi,b['label'],ii,mid or '',it.get('name',''),e['mode'] if e else '',it.get('sets',''),dose,it.get('rest',''),status])
csvfile('CONTROLE_PAR_PRESCRIPTION.csv',['Programme','Titre','Bloc','Intitulé','Étape','Mouvement','Nom','Mode','Séries','Cible','Repos','Contrôle automatique'],rows)
print('Index, fiches, références et identifiants historiques concordants.',len(E),len(P),len(rows))
print(Counter(r[-1] for r in rows))
print('Noms de mouvement non uniques après normalisation',sum(n>1 for n in names.values()))
