import os,json,time,sqlite3,stat,hashlib,collections,shutil,subprocess
from pathlib import Path
H=Path.home();D=H/'Downloads';R=D/'boatload';B=H/'.local/share/boatload'
def size(n):return (f'{n/1e9:.2f} GB' if n>=1e9 else f'{n/1e6:.1f} MB' if n>=1e5 else f'{n/1e3:.1f} KB').replace('.',',')
def emit(a,b):print(a+'\t'+str(b))
def fail(e):raise e
def run():
 emit('Mac · spazio libero',size(shutil.disk_usage(D).free))
 for job,name,path in [('boatload','Boatload',B/'controlli.jsonl'),('spazio','Spazio',B.parent/'spazio/spazio.csv')]:
  try:
   line=path.read_text().splitlines()[-1]
   a=json.loads(line) if job=='boatload' else dict(ora=line[:19])
   res=subprocess.run(['/bin/launchctl','list',os.getenv('BOATLOAD_JOB_PREFIX','local.')+job],capture_output=True)
   state='Non caricato' if res.returncode else 'Errore' if a.get('errori') or b'"LastExitStatus" = 1;' in res.stdout else 'In ritardo' if time.time()-path.stat().st_mtime>17*3600 else 'OK'
   emit(name,state+' · '+a['ora'][5:16].replace('T',' '))
  except Exception:emit(name,'Stato non disponibile')
 emit('Prenotazioni aperte',len(list(B.glob('*.ticket'))))
 if R.is_symlink():raise ValueError()
 projects=collections.Counter();groups=collections.defaultdict(list);total=0
 for d,dirs,files in os.walk(R,onerror=fail):
  for n in files:
   p=Path(d)/n;s=p.lstat()
   if n.startswith('.') or not stat.S_ISREG(s.st_mode):continue
   rel=p.relative_to(R).parts
   projects[rel[0] if len(rel)>1 else 'Generale']+=s.st_size;total+=1
   if 'cache' in rel[:-1] and s.st_nlink==1 and not s.st_flags&0x40000000:groups[s.st_size].append(p)
 emit('Boatload · '+str(total)+' file',size(sum(projects.values())))
 recent={}
 for p in D.iterdir():
  s=p.lstat()
  if not p.name.startswith('.') and stat.S_ISREG(s.st_mode) and time.time()-s.st_birthtime<604800:recent[p.name]=s
 emit('Download · 7 giorni',str(len(recent))+' file · '+size(sum(s.st_size for s in recent.values())))
 try:
  db=H/'Library/Application Support/com.NeatDownloadManager/NeatDB.db'
  con=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True,timeout=1)
  hits={n for n,b,t in con.execute("select filename,filesize,lasttry from downloads where status='Complete' and lasttry>?",(time.time()-8*86400,)) if n in recent and recent[n].st_size==b and abs(recent[n].st_birthtime-t)<86400}
  emit('Di cui compatibili con Neat',str(len(hits))+' · '+size(sum(recent[n].st_size for n in hits)))
 except Exception:emit('Neat','Registro non disponibile')
 dup=0
 for b,ps in groups.items():
  if len(ps)<2:continue
  seen=set()
  for p in ps:
   with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
    h=hashlib.sha256()
    for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
   if h.digest() in seen:dup+=b
   seen.add(h.digest())
 emit('Duplicati cache · potenziale',size(dup))
 print('#Progetti · dimensioni logiche')
 for k,n in projects.most_common():emit(k.replace('\n',' ').replace('\t',' '),size(n))
try:run()
except Exception as e:emit('Lettura incompleta',type(e).__name__)
