# MotifLoRA-Sikka · Generación de motivos textiles ikat de Sikka con LoRA

Adaptación de modelos de difusión texto→imagen (Stable Diffusion 1.5 y SDXL) mediante **LoRA** para generar motivos del tejido tradicional **ikat de Sikka** (Flores, Indonesia) a partir de prompts descriptivos.

Este repositorio contiene el pipeline de entrenamiento, los adaptadores entrenados y los resultados (métricas, tablas y figuras) de cada experimento.

---

## Contenido

| Carpeta | Qué contiene |
|---|---|
| [`notebooks/01_datos/`](notebooks/01_datos) | Preparación del dataset, partición y selección de clases/augmentation |
| [`notebooks/02_entrenamiento/`](notebooks/02_entrenamiento) | Notebooks de entrenamiento LoRA (pilotos, modelo C, línea base C_v3 y experimentos 21–26) |
| [`notebooks/03_evaluacion/`](notebooks/03_evaluacion) | Evaluación final, novedad/memorización y análisis de cada experimento frente a C_v3 |
| [`modelos/`](modelos) | Adaptadores LoRA entrenados: **C_v3** (SD 1.5, modelo principal) y **E26_SDXL** |
| [`resultados/`](resultados) | Métricas, tablas y figuras por experimento, y registro completo de ejecuciones |
| [`datos/`](datos) | Partición congelada, manifiestos y captions (sin imágenes) |
| [`herramientas/`](herramientas) | Ejecución reproducible de notebooks con RUN_ID y registro de experimentos |
| [`app/`](app) | Aplicación local de demostración (Gradio) |
| [`docs/`](docs) | Informe integral y resumen de métricas |

Los notebooks se publican **sin salidas**. Las salidas relevantes (métricas, tablas y figuras) están en [`resultados/`](resultados), organizadas por experimento y RUN_ID.

---

## Datos

- Dataset **Motif-Sikka v2**: 24 clases de motivos (origen Roboflow). Las imágenes no se incluyen; ver [`datos/README.md`](datos/README.md).
- Se trabaja con **7 clases**:
  - **figurativas:** `burung`, `manu_ata_bian` y `ruha`;
  - **geométricas:** `medeng_laa_waler`, `medeng_talin`, `medeng_turan_rua` y `sese_weor`.
- **Partición v3.1 congelada por pieza física**, para que no haya fugas entre conjuntos:
  - train: 804 imágenes de 230 piezas;
  - validación: 75 imágenes de 22 piezas;
  - test reservado.

  Archivo: [`datos/particion/PARTICION_CONGELADA_v3_1.json`](datos/particion/PARTICION_CONGELADA_v3_1.json).

## Método (línea base C_v3)

| Parámetro | Valor |
|---|---|
| Modelo base | Stable Diffusion 1.5 con U-Net DPO (`mhdang/dpo-sd1.5-text2image-v1`) |
| LoRA | rank 8, alpha 8, sobre `to_q`, `to_k`, `to_v` y `to_out.0` de la U-Net |
| Resolución | 512 px |
| Optimización | 600 actualizaciones, lr 1e-4 constante, batch 1 × acumulación 4, fp16 mixto, gradient checkpointing |
| Prompt | `a traditional Sikka ikat textile motif, {descripción}, flat graphic design` |
| Selección del checkpoint | mínima ε-MSE determinista en validación (nunca en test) |
| Hardware | RTX 5060 Laptop, 8 GB de VRAM |

## Experimentos y resultados

Métricas sobre **validación** (salvo el notebook 11, en test). Los valores vienen de los `resumen.json` de cada ejecución; el detalle está en [`resultados/REGISTRO_EXPERIMENTOS.md`](resultados/REGISTRO_EXPERIMENTOS.md).

| Exp. | Descripción | Resultado principal | Conclusión |
|---|---|---|---|
| 05 | Piloto LoRA condicionado por clase (300 act.) | val ε-MSE 0,16569 | Modelo B |
| 07 | LoRA con **prompts descriptivos** (modelo C) | sensibilidad al prompt 77,9 % (frente al 16,8 % del modelo base) | Modelo elegido |
| 08 | C + embeddings de clase aprendibles (modelo D) | sensibilidad 80,0 % | No sustituye a C |
| 11 | Evaluación final en **test** (usado una sola vez, protocolo congelado) | sensibilidad C 70 %; kNN 31,4 %; memorización 0/280 | — |
| 13 | Novedad y memorización | 0 copias detectadas | — |
| **19** | **Línea base C_v3** (partición v3.1) | val ε-MSE **0,16507**; sensibilidad **58,7 %**; kNN-HOG 34,3 % | **Modelo principal** |
| 21 | Captions estructurales por imagen | ε-MSE 0,16511; sensibilidad 54,7 %; geo-geo 0,607 | Sin mejora clara: cerrado |
| 22 | Muestreo equilibrado por pieza | ε-MSE 0,16513; kNN objetivo 25 → 35 %; control 38 → 30 % | Mejora parcial débil |
| 23 | Duración: 1200 actualizaciones | ε-MSE 0,16448; sensibilidad 69,3 %; kNN geo 42,5 %; púrpura 20,9 % | Mejora parcial (preliminar) |
| 26 | **SDXL base 1.0** (768 px) | sensibilidad **80,0 %**; geo-geo 0,428; púrpura **72,8 %** (real 4,4 %) | Clases más separadas, sesgo de color fuerte (preliminar) |

En todos los experimentos (21–26) la detección de memorización (SSCD) dio **0 casos** por encima del umbral. La evaluación humana ciega está pendiente, así que los veredictos de 22, 23 y 26 son preliminares y **C_v3 se mantiene como modelo principal**.

### Figuras

| Curva de entrenamiento de C_v3 | Galería de C_v3 por categoría |
|---|---|
| ![](resultados/19_linea_base_C_v3/20261129_201632/graficas/entrenamiento.png) | ![](resultados/19_linea_base_C_v3/20261129_201632/mosaicos/rejilla_categorias_C_descriptivo.png) |

| Geométricas, misma semilla: C_v3 | Geométricas, misma semilla: SDXL (E26) |
|---|---|
| ![](resultados/26_SDXL_base/analisis_20261212_140712/mosaicos/geometricas_misma_semilla_C_v3.png) | ![](resultados/26_SDXL_base/analisis_20261212_140712/mosaicos/geometricas_misma_semilla_E26.png) |

Más figuras:
- [`resultados/11_evaluacion_final/.../presentacion/`](resultados/11_evaluacion_final/20261129_143300/presentacion);
- las galerías de [`resultados/26_SDXL_base/analisis_20261212_140712/galerias/`](resultados/26_SDXL_base/analisis_20261212_140712/galerias).

### Métricas usadas
- **ε-MSE de validación:** pérdida de difusión determinista (semillas y timesteps fijos).
- **Sensibilidad al prompt:** % de imágenes de validación cuya pérdida es mínima con el prompt de su propia clase.
- **kNN-HOG:** % de imágenes generadas cuyo vecino más cercano (rasgos HOG) en train pertenece a la clase pedida.
- **Correlación geo-geo:** similitud media entre las cuatro clases geométricas (más baja = clases mejor separadas).
- **Púrpura (%):** proporción de píxeles en el rango magenta/púrpura (sesgo de color frente a los datos reales).
- **SSCD:** detección de copias del conjunto de entrenamiento (memorización).

La guía completa está en [`docs/`](docs).

## Modelos

| Modelo | Base | Archivo |
|---|---|---|
| [C_v3](modelos/C_v3) | SD 1.5 (U-Net DPO) | `pytorch_lora_weights.safetensors` (6 MB) |
| [E26_SDXL](modelos/E26_SDXL) | SDXL base 1.0 | `pytorch_lora_weights.safetensors` (47 MB) |

Ejemplo de uso con 🧨 diffusers:

```python
import torch
from diffusers import StableDiffusionPipeline, UNet2DConditionModel

unet = UNet2DConditionModel.from_pretrained("mhdang/dpo-sd1.5-text2image-v1", subfolder="unet", torch_dtype=torch.float16)
pipe = StableDiffusionPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", unet=unet,
                                               torch_dtype=torch.float16, safety_checker=None).to("cuda")
pipe.load_lora_weights("modelos/C_v3", weight_name="pytorch_lora_weights.safetensors")

prompt = "a traditional Sikka ikat textile motif, large stylized birds with long tails perched among leafy branches and flowers, flat graphic design"
pipe(prompt, num_inference_steps=30, guidance_scale=7.5).images[0].save("burung.png")
```

Los prompts descriptivos de cada clase están en [`modelos/C_v3/prompts.json`](modelos/C_v3/prompts.json).

## Reproducción

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt     # torch con CUDA 12.8: ver https://pytorch.org
```

1. Coloca las imágenes del dataset según [`datos/README.md`](datos/README.md).
2. Los notebooks usan rutas absolutas del entorno original (`/home/ronaldo/...`); ajústalas en la primera celda de configuración de cada uno.
3. Ejecuta cada notebook con la herramienta de registro: genera el RUN_ID, guarda las salidas y actualiza el registro.

   ```bash
   python herramientas/ejecutar_notebook.py notebooks/02_entrenamiento/19_Linea_Base_C_v3.ipynb \
       --experimento 19 --nombre 19_Linea_Base_C_v3 --tipo entrenamiento \
       --res-base <carpeta_resultados>/linea_base_c_v3 --var-run-id MOTIF19_RUN_ID
   ```

Orden recomendado: `01` → `04` → `07` → `19` → (`21`, `22`, `23`, `26`) → análisis `*h`.

## Limitaciones
- El conjunto de **test ya se usó una vez** (notebook 11, protocolo congelado); las comparaciones posteriores se hacen solo en validación.
- Las **clases geométricas** siguen siendo el punto débil: se parecen entre sí y tienden al color púrpura.
- Con pocas piezas por clase en validación (p. ej., `medeng_talin` tiene 1), las métricas por clase son solo descriptivas.
- La evaluación humana ciega de los experimentos 21–26 está pendiente.

## Autor
Ronaldo Rodríguez Acevedo ([@ronaldordz7](https://github.com/ronaldordz7))
