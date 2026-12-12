# Resumen técnico · 13 novedad y memorización · 20261129_162032

- 70 generadas de C (notebook 11) × 874 fotos de train · 8 detectores → 489440 comparaciones. Sin entrenamiento, sin generación y sin test; val solo como referencia de fotos independientes.
- Calibración: 2002 consultas positivas (13 transformaciones × 154 fotos de train) y negativos de otras fuentes (874 train + 95 val). Umbral = máx. de los p99 de los negativos.

## Capacidad de detección (TPR %, copias conocidas)
| transformacion | phash | dhash | ssim | gris | hog | vae | parche | parche_coherente |
|---|---|---|---|---|---|---|---|---|
| identidad | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 |
| recorte_80 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 |
| recorte_60 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| rot_5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| rot_10 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| brillo_+20 | 99.000 | 58.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 |
| brillo_-20 | 99.000 | 60.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 |
| contraste_+20 | 99.000 | 60.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 |
| contraste_-20 | 99.000 | 62.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 |
| escala_50 | 100.000 | 71.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 | 100.000 |
| tf_train | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 |
| vae | 95.000 | 64.000 | 100.000 | 100.000 | 95.000 | 100.000 | 100.000 | 100.000 |
| tf_train+vae | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 |

Media en tf_train, tf_train+vae, vae, recorte_80 y rot_5: gris 20 %, ssim 20 %, parche 20 %, vae 20 %, parche_coherente 20 %, hog 19 %, phash 19 %, dhash 13 %. Detector principal: **ssim**. Detectores con ≥ 80 %: ninguno.

## Generadas frente a controles
| index | umbral | gen_nn_mediana | gen_nn_max | val_nn_mediana | val_nn_p99 | pos_tf_train+vae_mediana | generadas_que_superan |
|---|---|---|---|---|---|---|---|
| phash | 0.969 | 0.688 | 0.781 | 0.719 | 0.877 | 0.750 | 0.000 |
| dhash | 1.000 | 0.734 | 0.859 | 0.781 | 0.923 | 0.797 | 0.000 |
| ssim | 0.714 | 0.069 | 0.110 | 0.127 | 0.399 | 0.124 | 0.000 |
| gris | 0.930 | 0.113 | 0.194 | 0.252 | 0.632 | 0.278 | 0.000 |
| hog | 0.939 | 0.583 | 0.786 | 0.659 | 0.906 | 0.818 | 0.000 |
| vae | 0.787 | 0.081 | 0.119 | 0.166 | 0.493 | 0.154 | 0.000 |
| parche | 0.245 | 0.000 | 0.000 | 0.000 | 0.020 | 0.000 | 0.000 |
| parche_coherente | 0.245 | 0.000 | 0.000 | 0.000 | 0.020 | 0.000 | 0.000 |

- Generadas marcadas por **detectores fiables**: **0 / 70** []
- Generadas marcadas por **cualquier** detector: 0 / 70 []
- Pares de generadas por encima del umbral de copia: {'gris': 0, 'hog': 0, 'vae': 0, 'phash': 0}

## Diversidad
| detector | gen: misma categoría, distinta semilla | gen: distinta categoría, misma semilla | gen: distinta categoría y semilla | real train: misma categoría, otra fuente | máx. entre generadas | umbral copia |
|---|---|---|---|---|---|---|
| gris | 0.012 | 0.556 | 0.005 | 0.060 | 0.801 | 0.930 |
| hog | 0.374 | 0.459 | 0.271 | 0.189 | 0.897 | 0.939 |
| vae | 0.016 | 0.503 | 0.012 | 0.042 | 0.758 | 0.787 |
| phash | 0.526 | 0.675 | 0.514 | 0.533 | 0.844 | 0.969 |

## Limitaciones
- Solo se detecta lo que los detectores calibrados pueden detectar (ver la tabla TPR). Sin SSCD, LPIPS ni embeddings semánticos.
- Los negativos «misma categoría, otra fuente» incluyen tejidos tradicionales realmente parecidos: el umbral no puede separar una copia de una reinterpretación muy fiel del mismo motivo.
- Con 22 fotos por categoría en la calibración, cada TPR tiene un error de unos ±5–10 puntos.

---
**Nota (29/11/2026, añadida):** los umbrales de esta ejecución no detectan copias recortadas o giradas (TPR ≈ 0 % con tf_train) y están inflados por fotos duplicadas en train. El análisis complementario con detección alineada y comparación sin umbral está en `evaluacion_novedad_alineada/20261129_163358` (notebook 13b), que es el que sustenta la conclusión.
