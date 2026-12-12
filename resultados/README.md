# Resultados

Una carpeta por experimento; dentro, una subcarpeta por ejecución con su RUN_ID (`AAAAMMDD_HHMMSS`). Cada ejecución contiene, según el caso:

- `resumen.json`, con `estado` y `metricas_principales`, y `resumen_tecnico.md`;
- `config.json`, con todos los hiperparámetros, y `resultado_entrenamiento.json`;
- `actualizaciones.csv` (curva de entrenamiento), `validacion*.csv` y `sensibilidad_*.csv`;
- `tablas/` con las métricas de los análisis, y `graficas/`, `mosaicos/`, `galerias/` y `presentacion/` con las figuras.

| Carpeta | Notebook |
|---|---|
| `01_preparacion_dataset/` | 01 · inventario, depuración y partición inicial |
| `04_seleccion_augmentation/` | 04 · selección de clases y augmentation |
| `05_piloto_condicionado/` | 05 · modelo B |
| `07_modelo_C_prompts_descriptivos/` | 07 · modelo C |
| `08_embeddings_aprendibles/` | 08 · modelo D |
| `11_evaluacion_final/` | 11 · evaluación en test (única vez) |
| `13_novedad_memorizacion/` | 13 · novedad y memorización |
| `19_linea_base_C_v3/` | 19 · **línea base C_v3** |
| `21_captions_estructurales/` | 21 (entrenamiento) + 21h (análisis) |
| `22_muestreo_por_pieza/` | 22 + 22h |
| `23_duracion_1200/` | 23 + 23h |
| `26_SDXL_base/` | 26 + 26h |

- [`REGISTRO_EXPERIMENTOS.md`](REGISTRO_EXPERIMENTOS.md) y `registro_experimentos.json` contienen el historial completo de ejecuciones, incluidas las de validación y las fallidas, que aquí no se publican.
- Las rutas que aparecen dentro de los archivos son las del entorno original.
- No se incluyen las muestras generadas sueltas, los checkpoints intermedios ni el material de la evaluación ciega (pendiente).
