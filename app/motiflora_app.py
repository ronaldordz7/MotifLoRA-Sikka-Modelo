"""MotifLoRA-Sikka — Generador de Motivos Textiles (aplicación local de demostración).

Modelo: Stable Diffusion 1.5 con U-Net Diffusion-DPO + LoRA C (notebook 07, 600 actualizaciones,
prompts descriptivos). El muestreo es idéntico al de los notebooks 07, 08 y 11 (DPMSolver++, 30 pasos,
CFG 7,5, latentes iniciales generados en CPU por semilla), así que una semilla produce la misma imagen
que en la evaluación.

Uso (desde la terminal WSL de VS Code):
    cd /home/ronaldo/proyectos/ModelosGenerativos
    .venv/bin/python app/motiflora_app.py            # abre http://127.0.0.1:7860
    .venv/bin/python app/motiflora_app.py --prueba   # autocomprobación sin interfaz

Solo escucha en 127.0.0.1 (sin share ni acceso desde la red).
"""
import os

MODELOS_DIR_STR = "/home/ronaldo/modelos/generativos"
os.environ["HF_HOME"] = f"{MODELOS_DIR_STR}/huggingface"
os.environ["HF_HUB_CACHE"] = f"{MODELOS_DIR_STR}/huggingface/hub"
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"

import argparse
import hashlib
import json
import random
import threading
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import torch
from PIL import Image, PngImagePlugin

MODELOS_DIR = Path(MODELOS_DIR_STR)
LORA_C = MODELOS_DIR / "lora" / "piloto_prompts_descriptivos" / "20261127_144344" / "mejor"
MUESTRAS_07 = MODELOS_DIR / "resultados" / "piloto_prompts_descriptivos" / "20261127_144344" / "muestras" / "descriptivo"
EVAL_DIR = MODELOS_DIR / "resultados" / "evaluacion_final"
SALIDA_DIR = MODELOS_DIR / "resultados" / "demo_app"
BASE = ("stable-diffusion-v1-5/stable-diffusion-v1-5", "451f4fe16113bff5a5d2269ed5ad43b0592e9a14")
DPO = ("mhdang/dpo-sd1.5-text2image-v1", "66867e753736784565604ee38829e5039c8b85e7")
PASOS, CFG, RES = 30, 7.5, 512
LAT = RES // 8
DEVICE = torch.device("cuda")

PLANTILLA = "a traditional Sikka ikat textile motif, {descripcion}, flat graphic design"
CATEGORIAS = {   # clave: (nombre visible, tipo, descripción en español, descripción del prompt = entrenamiento de C)
    "burung": ("Burung (aves)", "figurativa", "Aves estilizadas de cola larga posadas entre ramas con hojas y flores.",
               "large stylized birds with long tails perched among leafy branches and flowers"),
    "manu_ata_bian": ("Manu ata bian (figuras humanas)", "figurativa", "Filas de figuras humanas altas y estilizadas con los brazos levantados.",
                      "rows of tall standing stylized human figures with raised arms"),
    "medeng_laa_waler": ("Medeng laa waler (medallones ovalados)", "geométrica",
                         "Columnas verticales de grandes medallones ovalados rellenos de pequeños ornamentos geométricos.",
                         "vertical columns of large oval medallions filled with small geometric ornaments"),
    "medeng_talin": ("Medeng talin (celosía de rombos)", "geométrica",
                     "Celosía densa de rombos de líneas finas que encierran pequeñas flores cruciformes.",
                     "dense diamond lattice of thin lines enclosing small cross-shaped flowers"),
    "medeng_turan_rua": ("Medeng turan rua (rombo central)", "geométrica",
                         "Un gran medallón romboidal central, simétrico, relleno de ornamentos florales con ganchos.",
                         "one large central diamond medallion filled with hooked floral ornaments, symmetric"),
    "ruha": ("Ruha (ciervos)", "figurativa", "Ciervos estilizados con astas ramificadas entre flores y ramas con hojas.",
             "stylized deer with branching antlers standing among flowers and leafy branches"),
    "sese_weor": ("Sese weor (figuras angulares)", "geométrica",
                  "Grandes figuras angulares con estrellas radiales, ganchos y espirales en S.",
                  "large angular figures with radiating star shapes, hooks and S-shaped spirals"),
}
ORDEN = ["burung", "manu_ata_bian", "medeng_laa_waler", "medeng_talin", "medeng_turan_rua", "ruha", "sese_weor"]
PROMPTS = {c: PLANTILLA.format(descripcion=CATEGORIAS[c][3]) for c in ORDEN}


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def resolver_local(repo, revision, archivos):
    from huggingface_hub import hf_hub_download
    rutas = {f: Path(hf_hub_download(repo, f, revision=revision, local_files_only=True)) for f in archivos}
    raiz = rutas[archivos[0]].parents[len(Path(archivos[0]).parts) - 1]
    assert all(r == raiz / f for f, r in rutas.items())
    return raiz


class MotifLoRA:
    """Carga el modelo C una sola vez y genera imágenes con el protocolo de evaluación."""

    def __init__(self):
        from diffusers import AutoencoderKL, DPMSolverMultistepScheduler, UNet2DConditionModel
        from diffusers.training_utils import cast_training_params
        from peft import LoraConfig
        from peft.utils import set_peft_model_state_dict
        from safetensors.torch import load_file
        from transformers import CLIPTextModel, CLIPTokenizer

        assert torch.cuda.is_available(), "CUDA no disponible"
        t0 = time.perf_counter()
        prompts_c = json.loads((LORA_C / "prompts.json").read_text())["prompts"]
        assert all(prompts_c[c] == PROMPTS[c] for c in ORDEN), "Los prompts no coinciden con los de entrenamiento de C"
        ruta_base = resolver_local(*BASE, ["vae/config.json", "tokenizer/vocab.json", "text_encoder/config.json", "scheduler/scheduler_config.json"])
        ruta_dpo = resolver_local(*DPO, ["unet/config.json", "unet/diffusion_pytorch_model.safetensors"])

        tok = CLIPTokenizer.from_pretrained(ruta_base, subfolder="tokenizer")
        clip = CLIPTextModel.from_pretrained(ruta_base, subfolder="text_encoder", variant="fp16", torch_dtype=torch.float16,
                                             use_safetensors=True).to(DEVICE).eval()
        ids = tok([PROMPTS[c] for c in ORDEN] + [""], padding="max_length", max_length=tok.model_max_length,
                  truncation=True, return_tensors="pt").input_ids.to(DEVICE)
        with torch.no_grad():
            e = clip(ids)[0]
        self.emb = {c: e[k].contiguous() for k, c in enumerate(ORDEN)}
        self.emb_vacio = e[-1:].contiguous()
        del clip, e
        torch.cuda.empty_cache()

        self.vae = AutoencoderKL.from_pretrained(ruta_base, subfolder="vae", torch_dtype=torch.float16, use_safetensors=True).to(DEVICE).eval()
        self.sf = self.vae.config.scaling_factor
        self.unet = UNet2DConditionModel.from_pretrained(ruta_dpo, subfolder="unet", torch_dtype=torch.float16, use_safetensors=True).to(DEVICE)
        self.unet.requires_grad_(False)
        cfg = json.loads((LORA_C / "lora_config.json").read_text())
        self.unet.add_adapter(LoraConfig(r=cfg["r"], lora_alpha=cfg["lora_alpha"], init_lora_weights="gaussian",
                                         target_modules=cfg["target_modules"]))
        cast_training_params(self.unet, dtype=torch.float32)
        sd = load_file(str(LORA_C / "lora_peft.safetensors"))
        res = set_peft_model_state_dict(self.unet, {k: v.to(DEVICE) for k, v in sd.items()}, adapter_name="default")
        assert not getattr(res, "unexpected_keys", []), "Claves inesperadas al cargar el LoRA C"
        self.unet.requires_grad_(False); self.unet.eval(); self.unet.enable_adapters()
        self.sched = DPMSolverMultistepScheduler.from_pretrained(ruta_base, subfolder="scheduler")
        self.lock = threading.Lock()
        self.info = {
            "modelo": "MotifLoRA-Sikka · modelo C (LoRA con prompts descriptivos)",
            "adaptador": str(LORA_C), "sha256_lora_peft": sha256(LORA_C / "lora_peft.safetensors"),
            "lora": f"rank {cfg['r']}, alpha {cfg['lora_alpha']}, módulos {', '.join(cfg['target_modules'])}",
            "entrenamiento": "notebook 07 · 600 actualizaciones · 874 imágenes de train · desde la U-Net Diffusion-DPO",
            "unet": f"{DPO[0]} @ {DPO[1][:10]}", "base (VAE, CLIP, scheduler)": f"{BASE[0]} @ {BASE[1][:10]}",
            "muestreo": f"DPMSolver++ · {PASOS} pasos · CFG {CFG} · {RES}×{RES} · fp16",
            "gpu": torch.cuda.get_device_name(0), "carga_s": round(time.perf_counter() - t0, 1),
            "vram_gib": round(torch.cuda.memory_allocated() / 2**30, 2),
        }

    @torch.no_grad()
    def generar(self, clase, semilla):
        with self.lock:
            torch.cuda.synchronize(); t0 = time.perf_counter()
            self.sched.set_timesteps(PASOS, device=DEVICE)
            lat = torch.randn((1, 4, LAT, LAT), generator=torch.Generator().manual_seed(int(semilla))).to(DEVICE)
            lat = lat * self.sched.init_noise_sigma
            cond = torch.cat([self.emb_vacio, self.emb[clase].unsqueeze(0)])
            for t in self.sched.timesteps:
                x = self.sched.scale_model_input(torch.cat([lat, lat]), t)
                with torch.autocast("cuda", dtype=torch.float16):
                    eps = self.unet(x, t, encoder_hidden_states=cond).sample.float()
                u, c = eps.chunk(2)
                lat = self.sched.step(u + CFG * (c - u), t, lat).prev_sample
            y = self.vae.decode((lat / self.sf).to(torch.float16)).sample
            if not torch.isfinite(y).all():
                self.vae.float(); y = self.vae.decode(lat.float() / self.sf).sample; self.vae.half()
            img = ((y[0].float().clamp(-1, 1) + 1) * 127.5).round().to(torch.uint8).permute(1, 2, 0).cpu().numpy()
            torch.cuda.synchronize()
            return Image.fromarray(img), time.perf_counter() - t0


def metricas_evaluacion():
    # Lee las métricas reales del notebook 11 más reciente (si existe).
    runs = sorted(p for p in EVAL_DIR.glob("*/resumen.json")) if EVAL_DIR.is_dir() else []
    if not runs:
        return "_Aún no hay resultados del notebook 11._"
    r = json.loads(runs[-1].read_text())
    lin = [f"**Evaluación final** (`{runs[-1].parent.name}`, protocolo congelado; test usado una vez)", ""]
    for s in r.get("sensibilidad_todas", []):
        if s["modelo"] == "C" and s["clase"] == "TODAS":
            lin.append(f"- Sensibilidad al condicionamiento ({s['conjunto']}): **{s['acierto_imagen_%']:.1f} %** "
                       f"(IC95 {s.get('IC95_lo', float('nan')):.0f}–{s.get('IC95_hi', float('nan')):.0f}; azar 14,3 %) — no es precisión visual")
    for m in r.get("imagen", []):
        if m["modelo"] == "C":
            lin.append(f"- Fidelidad estructural kNN-HOG: {m['knn_acierto_%']:.0f} % (figurativas {m['knn_figurativas_%']:.0f} %, "
                       f"geométricas {m['knn_geometricas_%']:.0f} %; techo en fotos reales {100 * r['knn_techo_real']['test']:.0f} %)")
    lin.append("- Limitación conocida: las 4 categorías geométricas tienden a generar celosías parecidas entre sí.")
    return "\n".join(lin)


def guardar(img, params):
    carpeta = SALIDA_DIR / datetime.now().strftime("%Y%m%d"); carpeta.mkdir(parents=True, exist_ok=True)
    base = f"{datetime.now().strftime('%H%M%S')}_{params['categoria']}_s{params['semilla']}"
    meta = PngImagePlugin.PngInfo(); meta.add_text("motiflora", json.dumps(params, ensure_ascii=False))
    img.save(carpeta / f"{base}.png", pnginfo=meta)
    (carpeta / f"{base}.json").write_text(json.dumps(params, indent=2, ensure_ascii=False))
    return carpeta / f"{base}.png"


def prueba(modelo):
    # Autocomprobación: la semilla 1000 debe reproducir la imagen guardada en el notebook 07 (lote 5 → diferencias mínimas).
    print(json.dumps(modelo.info, indent=1, ensure_ascii=False))
    for c in ("burung", "medeng_turan_rua"):
        img, dt = modelo.generar(c, 1000)
        ref = np.asarray(Image.open(MUESTRAS_07 / f"C_descriptivo_{c}_s1000.png").convert("RGB")).astype(np.int16)
        dif = float(np.abs(ref - np.asarray(img).astype(np.int16)).mean())
        print(f"{c} s1000: {dt:.2f} s · tamaño {img.size} · dif. media vs notebook 07 = {dif:.2f} (0–255)")
        assert img.size == (RES, RES) and dif < 8, "La imagen no reproduce la del notebook 07"
    p = guardar(img, {"categoria": "medeng_turan_rua", "semilla": 1000, "prueba": True, "prompt": PROMPTS["medeng_turan_rua"]})
    print("Guardado de prueba:", p)
    print("PRUEBA OK")


def interfaz(modelo):
    import gradio as gr
    opciones = [(f"{CATEGORIAS[c][0]} · {CATEGORIAS[c][1]}", c) for c in ORDEN]

    def descripcion(c):
        n, tipo, es, _ = CATEGORIAS[c]
        aviso = ("\n\n> ⚠ Categoría geométrica: el modelo reproduce el estilo y la paleta, pero a menudo genera una celosía "
                 "genérica en lugar de la estructura característica." if tipo == "geométrica" else "")
        return f"### {n}\n*{tipo}* — {es}\n\n**Prompt:** `{PROMPTS[c]}`{aviso}"

    def generar(c, semilla, aleatoria):
        semilla = random.randint(0, 2**31 - 1) if aleatoria or semilla is None else int(semilla)
        img, dt = modelo.generar(c, semilla)
        params = {"aplicacion": "MotifLoRA-Sikka — Generador de Motivos Textiles", "categoria": c, "semilla": semilla,
                  "prompt": PROMPTS[c], "pasos": PASOS, "cfg": CFG, "resolucion": [RES, RES], "scheduler": "DPMSolverMultistepScheduler",
                  "adaptador": modelo.info["adaptador"], "sha256_lora_peft": modelo.info["sha256_lora_peft"],
                  "unet": modelo.info["unet"], "tiempo_s": round(dt, 2), "fecha": datetime.now().isoformat(timespec="seconds")}
        return img, semilla, params, f"Generada en {dt:.1f} s · semilla **{semilla}** · {RES}×{RES}"

    def guardar_ui(img, params):
        if img is None or not params:
            return "Primero genera una imagen."
        return f"Guardada en `{guardar(img if isinstance(img, Image.Image) else Image.fromarray(img), params)}` (+ .json con los parámetros)"

    with gr.Blocks(title="MotifLoRA-Sikka — Generador de Motivos Textiles") as demo:
        gr.Markdown("# MotifLoRA-Sikka — Generador de Motivos Textiles\nGeneración condicionada de motivos de tejido ikat de Sikka "
                    "(Flores, Indonesia) con Stable Diffusion 1.5 + LoRA entrenado sobre el dataset Motif-Sikka-ROI v2.")
        params = gr.State({})
        with gr.Row():
            with gr.Column(scale=1):
                cat = gr.Dropdown(opciones, value="burung", label="Categoría")
                desc = gr.Markdown(descripcion("burung"))
                with gr.Row():
                    semilla = gr.Number(value=1000, precision=0, label="Semilla")
                    aleatoria = gr.Checkbox(value=False, label="Semilla aleatoria")
                btn = gr.Button("Generar 512 × 512", variant="primary")
                btn_g = gr.Button("Guardar imagen y parámetros")
                estado = gr.Markdown()
            with gr.Column(scale=1):
                salida = gr.Image(label="Imagen generada", type="pil", height=512, width=512, format="png")
                js = gr.JSON(label="Parámetros")
        with gr.Accordion("Modelo utilizado", open=False):
            gr.Markdown("\n".join(f"- **{k}**: {v}" for k, v in modelo.info.items()) + "\n\n" + metricas_evaluacion())
        cat.change(descripcion, cat, desc)
        btn.click(generar, [cat, semilla, aleatoria], [salida, semilla, params, estado]).then(lambda p: p, params, js)
        btn_g.click(guardar_ui, [salida, params], estado)
    demo.queue(default_concurrency_limit=1)
    demo.launch(server_name="127.0.0.1", server_port=int(os.environ.get("MOTIF_PUERTO", 7860)), share=False, inbrowser=False,
                show_error=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prueba", action="store_true", help="autocomprobación sin interfaz")
    a = ap.parse_args()
    print("Cargando el modelo C (una sola vez)…")
    m = MotifLoRA()
    print(f"Modelo cargado en {m.info['carga_s']} s · VRAM {m.info['vram_gib']} GiB")
    prueba(m) if a.prueba else interfaz(m)
