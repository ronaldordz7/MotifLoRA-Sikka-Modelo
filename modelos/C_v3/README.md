# C_v3 · LoRA sobre Stable Diffusion 1.5 (modelo principal)

| | |
|---|---|
| Entrenamiento | Notebook [`19_Linea_Base_C_v3`](../../notebooks/02_entrenamiento/19_Linea_Base_C_v3.ipynb), RUN `20261129_201632` |
| Base | U-Net `mhdang/dpo-sd1.5-text2image-v1` + `stable-diffusion-v1-5/stable-diffusion-v1-5` (VAE y CLIP) |
| LoRA | rank 8 / alpha 8, `to_q`, `to_k`, `to_v` y `to_out.0` (U-Net) |
| Datos | Partición v3.1: 804 imágenes de train, 7 clases |
| Entrenamiento | 600 actualizaciones a 512 px, lr 1e-4 |
| Checkpoint | Paso 600: mínima ε-MSE de validación (0,16507) |
| Métricas (val) | Sensibilidad al prompt 58,7 %; kNN-HOG 34,3 %; sin memorización detectada |

## Archivos
- `pytorch_lora_weights.safetensors`: pesos en formato diffusers (`pipe.load_lora_weights`).
- `lora_config.json`: configuración PEFT.
- `prompts.json`: plantilla y prompt descriptivo de cada clase.
- `seleccion.json`: criterio y paso del checkpoint elegido.

Ejemplo de uso: ver el [README principal](../../README.md#modelos).
