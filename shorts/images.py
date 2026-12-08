"""Scene images: SDXL-Turbo, 3 candidates per beat, CLIP picks the best match, Real-ESRGAN x2 upscale.
Usage: python3 images.py WORK name [name ...]"""
import os, sys, json, numpy as np, torch
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from spec import SHORTS, CLAY
WORK = sys.argv[1]; NAMES = sys.argv[2:] or list(SHORTS)
torch.set_num_threads(4)
from diffusers import AutoPipelineForText2Image
pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", dtype=torch.bfloat16, variant="fp16", low_cpu_mem_usage=True)
pipe.set_progress_bar_config(disable=True)
from transformers import CLIPModel, CLIPProcessor
cm = CLIPModel.from_pretrained("openai/clip-vit-base-patch32").eval(); cp = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
from spandrel import ModelLoader
esr = ModelLoader().load_from_file(f"{WORK}/models_esr/RealESRGAN_x2plus.pth").eval()
NEG = "deformed face, extra fingers, extra arms, blurry, text, watermark"
def score(ims, prompt):
    with torch.no_grad():
        x = cp(text=[prompt[:300]], images=ims, return_tensors="pt", padding=True, truncation=True)
        return cm(**x).logits_per_image[:, 0].tolist()
def upscale(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255; x = torch.from_numpy(a).permute(2, 0, 1)[None]; h = x.shape[2] // 2; ov = 16
    with torch.no_grad(): p = esr(x[:, :, :h + ov]); q = esr(x[:, :, h - ov:]); y = torch.cat([p[:, :, :2 * h], q[:, :, 2 * ov:]], 2)
    return Image.fromarray((y[0].permute(1, 2, 0).clamp(0, 1).numpy() * 255).astype(np.uint8))
for n in NAMES:
    d = f"{WORK}/{n}"; os.makedirs(f"{d}/cand", exist_ok=True); os.makedirs(f"{d}/hd", exist_ok=True)
    for i, line in enumerate(SHORTS[n]["lines"]):
        for b, (tw, prompt) in enumerate(line[3]):
            out = f"{d}/hd/{i}_{b}.png"
            if prompt == "PACK" or os.path.exists(out): continue
            ims = []
            for s in range(3):
                f = f"{d}/cand/{i}_{b}_{s}.png"
                if not os.path.exists(f):
                    pipe(prompt=prompt + ", " + CLAY, num_inference_steps=4, guidance_scale=0.0, width=576, height=1024,
                         generator=torch.Generator().manual_seed(1000 + i * 101 + b * 13 + s * 7919)).images[0].save(f)
                ims.append(Image.open(f).convert("RGB"))
            sc = score(ims, prompt); best = int(np.argmax(sc))
            json.dump({"pick": best, "scores": sc}, open(f"{d}/cand/{i}_{b}.json", "w"))
            upscale(ims[best]).save(out)
            print(n, i, b, "pick", best, flush=True)
    print(n, "done", flush=True)
