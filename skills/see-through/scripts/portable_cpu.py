"""Bounded CPU inference for the published See-through NF4 checkpoints on Windows.
Use the original body, head, depth and layer assembly stages. Stream packed linear
weights through RAM so that no additional full-precision checkpoint is needed.
"""
import os,sys,time,ctypes,threading,types,json,gc,shutil,argparse
from pathlib import Path
os.environ.update(CUDA_VISIBLE_DEVICES='-1',HF_HUB_OFFLINE='1',HF_HUB_DISABLE_TELEMETRY='1',TOKENIZERS_PARALLELISM='false',OMP_NUM_THREADS='8',MKL_NUM_THREADS='8',OPENBLAS_NUM_THREADS='4')
start=time.perf_counter()
def progress(*msg):
    print(round(time.perf_counter()-start,1),*msg,flush=True)
def ram():
    s=(ctypes.c_uint64*8)()
    s[0]=64
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)):raise OSError('Cannot query RAM')
    return s[2]/2**30,s[4]/2**30
def monitor():
    while True:
        free,commit=ram()
        if min(free,commit)<4 or shutil.disk_usage('C:/').free<7*2**30:
            progress('Paused for low available resources',free,commit)
            os._exit(73)
        time.sleep(1)
if os.name=='nt':
    if min(ram())<10:raise SystemExit('Need at least 10 GiB of free memory to start')
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)
    threading.Thread(target=monitor,daemon=True).start()
import torch
torch.set_num_threads(8)
torch.set_num_interop_threads(1)
torch.set_grad_enabled(False)
from safetensors import safe_open
from accelerate import init_empty_weights
from transformers import CLIPTokenizer,CLIPTextConfig,CLIPTextModel,CLIPTextModelWithProjection
from diffusers import AutoencoderKL,DDIMScheduler
import inference.scripts.inference_psd_quantized as st
from modules.layerdiffuse.vae import TransparentVAEDecoder
import cv2
cv2.setNumThreads(2)
progress('CPU mode. No CUDA. Threads:',torch.get_num_threads())
def linear(self,x,*args,**kwargs):
    # Official NF4 uses high nibble first. Each block has its own absolute scale.
    fp=torch.index_select(self.pairs,0,self.weight.reshape(-1).int()).view(-1,self.block)
    fp.mul_(self.scales[:,None])
    return torch.nn.functional.linear(x,fp.view(self.native_shape),self.bias)
def load(folder,kind):
    config=json.loads((folder/'config.json').read_text('utf8'))
    config.pop('quantization_config',None)
    with init_empty_weights():
        if kind=='unet':
            m=st.UNetFrameConditionModel.from_config(config)
        else:
            cls=CLIPTextModelWithProjection if kind=='text_encoder_2' else CLIPTextModel
            cfg=CLIPTextConfig.from_dict(config)
            cfg._attn_implementation='sdpa'
            cfg.dtype=torch.float32
            m=cls(cfg)
    f=next(folder.glob('*.safetensors'))
    with safe_open(f,framework='pt',device='cpu') as tensors:
        keys=set(tensors.keys())
        params=dict(m.named_parameters())
        for name,p in params.items():
            if name not in keys:raise ValueError('Missing '+name)
            layer,attr=name.rsplit('.',1)
            mod=m.get_submodule(layer)
            value=tensors.get_tensor(name)
            if name+'.absmax' in keys:
                meta=json.loads(bytes(tensors.get_tensor(name+'.quant_state.bitsandbytes__nf4').tolist()))
                assert meta['quant_type']=='nf4' and tuple(p.shape)==tuple(meta['shape']) and isinstance(mod,torch.nn.Linear)
                assert attr=='weight' and value.numel()*2==p.numel() and value.dtype==torch.uint8
                mod.native_shape=p.shape
                mod.block=meta['blocksize']
                mod.scales=tensors.get_tensor(name+'.absmax').float()
                codes=tensors.get_tensor(name+'.quant_map').float()
                mod.pairs=torch.cartesian_prod(codes,codes)
                mod.forward=types.MethodType(linear,mod)
            else:
                assert value.shape==p.shape,(name,value.shape,p.shape)
                value=value.float()
            setattr(mod,attr,torch.nn.Parameter(value,requires_grad=False))
        for name,buf in m.named_buffers():
            if name in keys:buf.copy_(tensors.get_tensor(name))
            if buf.is_meta:raise ValueError('meta buffer '+name)
    progress(kind,'ready',len(params),'tensors')
    return m.eval()
def reporter(unet,stage):
    calls=[0]
    def report(model,inputs,output):
        calls[0]+=1
        progress(stage,calls[0],'free GiB',round(ram()[0],1))
    unet.register_forward_hook(report)
def load_vae(base):
    return AutoencoderKL.from_pretrained(base/'vae',local_files_only=True,torch_dtype=torch.float32).eval()
def tokenizer(base,which='tokenizer'):
    return CLIPTokenizer.from_pretrained(str(base/which),local_files_only=True)
def run(a):
    base=Path(a.repo_id_layerdiff)
    other=Path(a.repo_id_depth)
    src=Path(a.srcp)
    dest=Path(a.save_dir)
    sub=dest/src.stem
    st.seed_everything(42)
    if not (a.depth_only or a.assemble_only):
        pipe=st.KDiffusionStableDiffusionXLPipeline(
             vae=load_vae(base),trans_vae=st.TransparentVAE.from_pretrained(base/'trans_vae',local_files_only=True,torch_dtype=torch.float32).eval(),
             text_encoder=load(base/'text_encoder','text_encoder'),text_encoder_2=load(base/'text_encoder_2','text_encoder_2'),
             tokenizer=tokenizer(base),tokenizer_2=tokenizer(base,'tokenizer_2'),unet=load(base/'unet','unet'),
             scheduler=None,add_watermarker=False)
        pipe.set_progress_bar_config(disable=True)
        pipe.cache_tag_embeds()
        reporter(pipe.unet,'LayerDiff3D')
        if not a.augment:
            TransparentVAEDecoder.estimate_augmented=TransparentVAEDecoder.estimate_single_pass
        progress('Starting color layers',a.resolution,a.steps)
        st.run_layerdiff(pipe,str(src),str(dest),42,a.steps,a.resolution)
        del pipe
        gc.collect()
        progress('Color layers finished')
    if not a.assemble_only:
        depth=st.MarigoldDepthPipeline(vae=load_vae(other),scheduler=DDIMScheduler.from_pretrained(str(other/'scheduler'),local_files_only=True),
               tokenizer=tokenizer(other),text_encoder=load(other/'text_encoder','text_encoder'),unet=load(other/'unet','unet'))
        depth.set_progress_bar_config(disable=True)
        depth.cache_tag_embeds()
        reporter(depth.unet,'Marigold')
        progress('Starting depth')
        st.run_marigold(depth,str(src),str(dest),42,min(a.resolution,384))
        del depth
        gc.collect()
    progress('Assembling PSD')
    st.further_extr(str(sub),rotate=False,save_to_psd=True,tblr_split=False)
    progress('Done')
    (sub/'stats.json').write_text(json.dumps(dict(device='cpu',precision='NF4/FP32',resolution=a.resolution,steps=a.steps,full_tta=a.augment,seconds=round(time.perf_counter()-start,1))),'utf8')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ['srcp','save_dir','repo_id_layerdiff','repo_id_depth']:p.add_argument('--'+name,required=True)
    p.add_argument('--steps',type=int,default=8,choices=range(4,31))
    p.add_argument('--resolution',type=int,default=384,choices=[384,512,640,768])
    p.add_argument('--depth-only',action='store_true')
    p.add_argument('--assemble-only',action='store_true')
    p.add_argument('--augment',action='store_true')
    a=p.parse_args()
    with torch.inference_mode():run(a)
