"""Offline See-through inference or read-only inspection of an existing PSD."""
from pathlib import Path
import argparse,os,sys,subprocess,importlib.util,io,json
from psd_tools import PSDImage
T=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('SEE_THROUGH_HOME',T/'see-through'))
TARGET=ROOT/'inference/scripts/inference_psd_quantized.py'
MODELS=Path(os.environ.get('SEE_THROUGH_MODELS',T/'see-through-models'))
REPOS={'--repo_id_layerdiff':'seethroughv0.0.2_layerdiff3d_nf4',
       '--repo_id_depth':'seethroughv0.0.1_marigold_nf4'}
def installed_models():
    args=[]
    index=T/'nf4-files.json'
    files=json.loads(index.read_text('utf8')) if index.is_file() else {}
    for flag,name in REPOS.items():
        root=MODELS/name
        expected=files.get(name,{})
        if not expected or not all((root/p).is_file() and (root/p).stat().st_size==size for p,size in expected.items()):
            return []
        args.extend([flag,str(root)])
    return args
def inspect(path):
    obj=PSDImage.open(path)
    layers=[layer.name for layer in obj.descendants()]
    pixels=[layer for layer in obj.descendants() if not layer.is_group() and layer.has_pixels()]
    print(json.dumps({'size':obj.size,'layers':layers,'pixel_layer_count':len(pixels)},ensure_ascii=False))
    return len(pixels)
def main():
    p=argparse.ArgumentParser()
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--check',action='store_true')
    g.add_argument('--inspect',type=Path)
    g.add_argument('--run',type=Path)
    p.add_argument('--output',type=Path)
    p.add_argument('--device',choices=['cpu','cuda'],default='cpu')
    p.add_argument('--resolution',type=int)
    p.add_argument('--steps',type=int,choices=range(4,31),metavar='4..30')
    p.add_argument('--augment',action='store_true',help='Use the slower full set of transparency augmentations')
    p.add_argument('--allow-weight-download',action='store_true')
    a=p.parse_args()
    if a.inspect:return inspect(a.inspect)
    if not TARGET.is_file():raise SystemExit('See-through inference sources missing')
    missing=[name for name in ['torch','torchvision','cv2','diffusers','transformers','bitsandbytes','accelerate','safetensors','kornia','einops'] if importlib.util.find_spec(name) is None]
    if a.check:
        from PIL import Image
        psd=PSDImage.new('RGBA',(16,16))
        for i,label in enumerate(['eyes','hair']):
            layer=psd.create_pixel_layer(Image.new('RGBA',(4,4),(128,55,200,255)),name=label,left=4*i)
            layer.name=['眼睛','头发'][i]
        f=io.BytesIO()
        psd.save(f)
        f.seek(0)
        if inspect(f)!=2:raise RuntimeError('PSD roundtrip failed')
        print('PSD I/O OK. Inference imports absent:',missing)
        local=bool(installed_models())
        adapter=Path(__file__).with_name('portable_cpu.py').is_file()
        print('Verified local model files present:',local)
        print('CPU adapter present:',adapter)
        if missing or not local or not adapter:raise SystemExit('Incomplete installation')
        return
    if missing:raise SystemExit('Missing packages: '+', '.join(missing))
    cpu=a.device=='cpu'
    sizes=[384,512,640,768] if cpu else [768,896,1024,1280]
    if a.resolution is None:a.resolution=384 if cpu else 1024
    if a.resolution not in sizes:p.error(f'{a.device} resolutions: {sizes}')
    if a.steps is None:a.steps=8 if cpu else 30
    source=a.run.absolute()
    if not source.is_file() or not a.output or source.suffix.lower() not in {'.png','.jpg','.jpeg','.webp'}:p.error('Pass an image file and a fresh --output directory')
    models=installed_models()
    if not models and a.allow_weight_download:
        from huggingface_hub import snapshot_download
        for flag,name in REPOS.items():
            models.extend([flag,snapshot_download('24yearsold/'+name,ignore_patterns=['.gitattributes'])])
    if not models:raise SystemExit('No complete local NF4 checkpoints. Check '+str(MODELS))
    out=a.output.resolve()
    out.mkdir(parents=True,exist_ok=False)
    env=dict(os.environ,PYTHONUTF8='1',PYTHONUNBUFFERED='1',PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1',HF_HUB_DISABLE_TELEMETRY='1',
             PYTHONPATH=os.pathsep.join(str(d) for d in [ROOT/'common',ROOT,ROOT/'annotators']))
    env.update(HF_HUB_OFFLINE='1',TRANSFORMERS_OFFLINE='1')
    if cpu:
        env['CUDA_VISIBLE_DEVICES']='-1'
        runner=Path(__file__).with_name('portable_cpu.py').absolute()
        mode=['--steps',str(a.steps)]
        if a.augment:mode.append('--augment')
    else:
        runner=TARGET
        mode=['--quant_mode','nf4','--group_offload','--save_to_psd','--num_inference_steps',str(a.steps)]
    cmd=[sys.executable,'-s','-B',str(runner),'--srcp',str(source),'--save_dir',str(out),
         '--resolution',str(a.resolution),*mode,*models]
    subprocess.run(cmd,cwd=ROOT,env=env,check=True)
    files=list(out.rglob('*.psd'))
    if not files:raise SystemExit('No PSD was written. Review pipeline logs.')
    for path in files:
        print(path)
        if inspect(path)<2:raise RuntimeError('No separate pixel layers')
if __name__=='__main__':main()

