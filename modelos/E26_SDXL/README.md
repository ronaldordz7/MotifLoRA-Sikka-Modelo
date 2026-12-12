# E26 · LoRA sobre SDXL base 1.0 (experimental)

| | |
|---|---|
| Entrenamiento | Notebook [`26_LoRA_SDXL_Base`](../../notebooks/02_entrenamiento/26_LoRA_SDXL_Base.ipynb), RUN `20261212_100726` |
| Base | `stabilityai/stable-diffusion-xl-base-1.0` + VAE fp16-fix |
| Configuración | La misma receta que C_v3 (LoRA rank 8, 600 actualizaciones), a 768 px (`original_size = 244` en los time_ids) |
| Checkpoint | Paso 600: ε-MSE de validación de 0,15961 a 0,15619 (−2,1 %) |
| Análisis | [`26h`](../../resultados/26_SDXL_base/analisis_20261212_140712) frente a C_v3 |

## Resultados frente a C_v3 (val, preliminares)

| Métrica | C_v3 | E26 |
|---|---|---|
| Sensibilidad al prompt | 58,7 % | **80,0 %** |
| Correlación geo-geo (menor es mejor) | 0,582 | **0,428** |
| kNN-HOG, geométricas | 25,0 % | 27,5 % |
| kNN-HOG, figurativas | **46,7 %** | 36,7 % |
| Píxeles púrpura (real: 4,4 %) | **29,3 %** | 72,8 % |
| Memorización (SSCD) | 0 | 0 |

Separa mucho mejor las clases que C_v3, pero muestra un **sesgo magenta/púrpura fuerte**. Veredicto automático: «mejora parcial no demostrada (preliminar)», con la evaluación ciega pendiente.

## Uso

```python
import torch
from diffusers import StableDiffusionXLPipeline, AutoencoderKL
vae = AutoencoderKL.from_pretrained("madebyollin/sdxl-vae-fp16-fix", torch_dtype=torch.float16)
pipe = StableDiffusionXLPipeline.from_pretrained("stabilityai/stable-diffusion-xl-base-1.0", vae=vae,
                                                 torch_dtype=torch.float16).to("cuda")
pipe.load_lora_weights("modelos/E26_SDXL", weight_name="pytorch_lora_weights.safetensors")
```
