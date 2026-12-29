"""Batch export trusted Material Maker graphs on Windows using the local Godot 4.8 runtime."""
from pathlib import Path
from PIL import Image
import subprocess,sys,os,argparse,tempfile,json
def main():
    m=Path(os.environ['MATERIAL_MAKER_HOME']) if os.environ.get('MATERIAL_MAKER_HOME') else None
    p=argparse.ArgumentParser()
    p.add_argument('material',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--target',default='Godot/Godot 4 Standard')
    p.add_argument('--size',type=int,choices=(256,512,1024,2048,4096),default=512)
    a=p.parse_args()
    if not m or not m.is_absolute():p.error("Set MATERIAL_MAKER_HOME to an absolute path")
    path=a.material.resolve(strict=True)
    if path.suffix.lower()!='.ptex':p.error('Expected a .ptex graph')
    graph=json.loads(path.read_text('utf-8-sig'))
    if not graph.get('nodes'):p.error('Missing graph nodes')
    out=a.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    wait=Path(__file__).with_name('wait_render.gd').resolve()
    args=[m/'godot48.exe','--main-pack',m/'material_maker.exe','--script',wait.as_posix(),'--export-material','--target',a.target,'--size',str(a.size),'-o',out.as_posix(),path.as_posix()]
    with tempfile.TemporaryDirectory(prefix='mm-') as temp:
        (Path(temp)/'material_maker_2/export_targets').mkdir(parents=True)
        r=subprocess.run(args,cwd=m,env=dict(os.environ,APPDATA=temp,LOCALAPPDATA=temp),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW,timeout=240)
    log=r.stdout.decode('utf-8','replace')
    outfiles=[f for f in out.rglob('*') if f.is_file() and f.stat().st_size]
    if r.returncode or 'SCRIPT ERROR:' in log or 'Cannot create gen' in log or not outfiles:
        print(log[:3500],file=sys.stderr)
        raise SystemExit('Export failed. Inspect the graph and output before retrying.')
    print('Exported', [f.name for f in outfiles])
    for f in outfiles:
        if f.suffix.lower()=='.png':
            with Image.open(f) as im:
                ranges=im.convert('RGB').getextrema()
                print(f.name,im.size,ranges)
                if not any(x!=y for x,y in ranges):print('Uniform texture. Verify this was intended.')
if __name__=='__main__':main()

