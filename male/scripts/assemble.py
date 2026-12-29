"""AdminM beta.2. Build each payload from the matching runtime output and the pinned character."""
from pathlib import Path
import hashlib,json,shutil,sys,zipfile
ROOT=Path(__file__).resolve().parents[1]
MALE='43b32309b47ce9166a7c2bcb15b07f6811a92ed1804ada5c75c8f932c0f84327'
SI='b4fceb89179900acdfda9120f2b45e614e0a738b40049b31e1bc5965526de2c0'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def require(x,n):
 if not x:raise ValueError(n)
def payload(player,build,male,dual=False):
 target=player/'payload'/('dual' if dual else 'core')
 target.mkdir(parents=True,exist_ok=True)
 files=['vodka-dual.exe' if dual else 'vodka-endmin.exe','Endmin.asi','HeadCam.asi']
 if dual:files.append('SiFace.asi')
 inputs=json.loads((build/'built.json').read_text())
 require(set(files)==set(inputs),'unexpected native build')
 for n in files:
  require(sha(build/n)==inputs[n],n)
  shutil.copyfile(build/n,target/n)
 patches=ROOT/('dual/importer' if dual else 'source/endmin-scenes')
 shutil.copytree(patches,target/'importer',ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 require(sha(male)==MALE,'unexpected male character')
 if not dual:shutil.copyfile(male,target/'Endmin.character')
 hashes={p.relative_to(target).as_posix():sha(p) for p in target.rglob('*') if p.is_file()}
 if dual:hashes.update({'Si.character':SI,'Endmin.character':MALE})
 (target/'core.sha256').write_text(''.join(hashes[n]+'  '+n+'\n' for n in sorted(hashes)),encoding='ascii',newline='\n')
def shared(player):
 for n in ['installer','docs','LICENSE',*[p.name for p in ROOT.glob('*.md')]]:
  if (ROOT/n).is_dir():shutil.copytree(ROOT/n,player/n,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
  else:shutil.copyfile(ROOT/n,player/n)
def archive(player,out):
 out.mkdir(parents=True,exist_ok=False)
 sums=''
 for group,src in [('Core',player),('Source',ROOT)]:
  name='AdminM-'+group+'-v1.0.0-beta.2.zip'
  with zipfile.ZipFile(out/name,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
   for p in sorted(src.rglob('*')):
    n=p.relative_to(src)
    if p.is_file() and not set(n.parts)&{'.git','__pycache__'} and p.suffix!='.pyc':
     data=p.read_bytes()
     z.writestr(zipfile.ZipInfo(n.as_posix(),(2026,12,29,0,0,0)),data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
  sums+=sha(out/name)+'  '+name+'\n'
 (out/'SHA256SUMS.txt').write_text(sums,encoding='ascii',newline='\n')
if __name__=='__main__':
 import tempfile
 if len(sys.argv)!=5:sys.exit('assemble.py SOLO_BUILD DUAL_BUILD Endmin.character OUT')
 solo,dual,male,out=map(Path,sys.argv[1:])
 with tempfile.TemporaryDirectory() as folder:
  player=Path(folder)
  shared(player)
  payload(player,solo,male)
  payload(player,dual,male,True)
  archive(player,out)
