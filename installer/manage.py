import hashlib,json,os,subprocess,sys,tempfile,shutil,re,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STATE=ROOT.parent/('.'+ROOT.name+'-state')
CONF=STATE/'config.json'
URL='https://github.com/SammdoDev/watch-goods-clipper.git'
NAME='watch-goods-clipper'
FILES='SKILL.md VERSION agents/openai.yaml assets/icon.svg scripts/check_clip.py references/feedback.md styles/guide.md presets/styles.json'.split()
def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args],timeout=40,env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='never'))
def version(data):
    v=data['VERSION'].decode().strip()
    if not re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+',v) or b'name: watch-goods-clipper' not in data['SKILL.md']: raise ValueError('VERSION atau SKILL.md tidak valid')
    json.loads(data['presets/styles.json'])
    return list(map(int,v.split('.')))
def digest(folder):
    h=hashlib.sha256()
    for f in sorted(folder.rglob('*')):
        if f.is_symlink(): raise ValueError('Symlink')
        if f.is_file(): h.update(f.relative_to(folder).as_posix().encode()+b'\0'+hashlib.sha256(f.read_bytes()).digest())
    return h.hexdigest()
def save(c):
    p=CONF.with_suffix('.tmp')
    p.write_text(json.dumps(c))
    p.replace(CONF)
def deploy(c,data):
    t=Path(c['folder'])/NAME
    v=version(data)
    if t.is_symlink() or (t.exists() and digest(t)!=c.get('hash')): raise ValueError('Folder lama atau perubahan lokal terdeteksi. Tidak ditimpa.')
    with tempfile.TemporaryDirectory(dir=t.parent) as tmp:
        s=Path(tmp)/NAME
        old=Path(tmp)/'old'
        for k in FILES:
            (s/k).parent.mkdir(exist_ok=True,parents=True)
            (s/k).write_bytes(data[k])
        new=digest(s)
        b=None
        if t.exists():
            b=STATE/uuid.uuid4().hex
            shutil.copytree(t,b)
            if digest(b)!=c['hash']: raise ValueError('Backup gagal')
            t.rename(old)
        try:
            s.rename(t)
            save(dict(c,version=v,hash=new,backup=str(b) if b else None,prior=c.get('hash')))
        except Exception:
            if not s.exists() and t.exists(): t.rename(s)
            if old.exists(): old.rename(t)
            raise
    print('Terpasang',v,t)
def update(c):
    if c.get('paused'): return
    if git('remote','get-url','origin').decode().strip()!=URL: raise ValueError('Periksa alamat origin')
    git('fetch','--no-tags','origin','refs/heads/main')
    rev=git('rev-parse','FETCH_HEAD').decode().strip()
    git('merge-base','--is-ancestor',c.get('rev','HEAD'),rev)
    data={k:git('show',rev+':'+k) for k in FILES}
    if version(data)>c['version']: deploy(dict(c,rev=rev),data)
    else: print('Belum ada rilis baru')
def main():
    op=sys.argv[1] if len(sys.argv)>1 else 'install'
    STATE.mkdir(exist_ok=True)
    if op=='install':
        if CONF.exists(): raise ValueError('Sudah terpasang. Gunakan update.')
        if len(sys.argv)>2: parent=sys.argv[2]
        else:
            from tkinter import filedialog
            parent=filedialog.askdirectory(title='Pilih folder induk skills Nexus Ops')
        if not parent:return
        folder=Path(parent).resolve(strict=True)
        if not folder.is_dir() or folder==ROOT or ROOT in folder.parents or folder/NAME==ROOT: raise ValueError('Folder tidak sesuai')
        deploy({'folder':str(folder)},{k:(ROOT/k).read_bytes() for k in FILES})
        return
    c=json.loads(CONF.read_text())
    if op=='launcher':
        from tkinter import filedialog
        app=filedialog.askopenfilename(title='Pilih Nexus Ops',filetypes=[('Nexus Ops','*.exe *.lnk')])
        if not app:return
        save(dict(c,app=app))
        p=STATE/'Buka Nexus Ops.cmd'
        with p.open('x',encoding='mbcs') as f:
            f.write('@echo off\n"'+sys.executable.replace('%','%%')+'" "'+str(Path(__file__).resolve()).replace('%','%%')+'" launch\nif errorlevel 1 pause\n')
        print(p)
    elif op=='launch':
        try:update(c)
        except Exception as e:print('Pembaruan dilewati',e)
        os.startfile(c['app'])
    elif op=='rollback':
        if not c['backup']:raise ValueError('Belum ada backup')
        b=Path(c['backup'])
        if digest(b)!=c['prior']:raise ValueError('Backup berubah')
        deploy(dict(c,paused=True),{k:(b/k).read_bytes() for k in FILES})
    elif op=='resume':
        c['paused']=False
        save(c)
        update(c)
    elif op=='update':update(c)
    elif op=='status':print(c['folder'],c['version'],'paused=',c.get('paused',False))
    else:raise ValueError('install / launcher / update / rollback / resume / status')
if __name__=='__main__':
    try:main()
    except Exception as e:sys.exit(str(e))
