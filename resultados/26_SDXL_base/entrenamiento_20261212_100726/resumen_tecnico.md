# Resumen técnico · 20261212_100726 (entrenamiento)

- Estado: **completado**
- Actualizaciones: 600 · épocas completas: 2 · tiempo: 7720.2 s · 4.392 s/actualización
- VRAM pico entrenamiento: 5.562 GiB asignada / 6.193 GiB reservada · pico global 5.732 GiB
- RAM disponible mínima: 3.61 GiB · RSS máx: 6.6 GiB
- Gradientes: mediana 0.0118, máx 0.022, 0 recortadas, 0 overflow
- Validación: upstream 0.15961 → mejor 0.15619 (-2.14 %) en el paso 600 · final 0.15619
- Mejor por sensibilidad ligera: paso 400 · igual presupuesto que B: paso 300
- Condición verificada en 2400 micro-pasos; hook attn2 y gradientes dependientes de la clase: OK

## Sensibilidad (val, diagnóstica)

| modelo | prompts | acierto/imagen % | acierto/config % | Δ rel % | rango medio | beneficio vs vacío % |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 26.7 | 20.3 | 0.0909 | 3.25 | -0.066 |
| C300_descriptivo | descriptivo | 80.0 | 44.5 | 0.3346 | 1.40 | 0.977 |
| C_descriptivo | descriptivo | 80.0 | 48.8 | 0.4485 | 1.32 | 0.923 |
| A_upstream | original | 9.3 | 12.5 | -0.0253 | 4.39 | -0.231 |

## Variación entre categorías (misma semilla; menor = más diferenciación)

| modelo | prompts | corr. entre categorías | fig-fig | geo-geo | fig-geo | corr. entre semillas |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 0.284 | 0.308 | 0.303 | 0.269 | -0.002 |
| A_upstream | original | 0.499 | 0.578 | 0.601 | 0.429 | -0.016 |
| C300_descriptivo | descriptivo | 0.390 | 0.421 | 0.414 | 0.370 | 0.005 |
| C_descriptivo | descriptivo | 0.401 | 0.437 | 0.428 | 0.378 | 0.018 |
| C_descriptivo | original | 0.632 | 0.661 | 0.668 | 0.606 | -0.003 |

## Memorización
- {"corr_vecino_val_real_mediana": 0.19394458830356598, "corr_vecino_val_real_p95": 0.2946394979953766, "C300_descriptivo_corr_vecino_mediana": 0.11290562152862549, "C_descriptivo_corr_vecino_mediana": 0.12984903156757355, "C300_descriptivo_corr_vecino_max": 0.17908614873886108, "C_descriptivo_corr_vecino_max": 0.21020525693893433, "C300_descriptivo_muestras_sobre_p95_val": 0, "C_descriptivo_muestras_sobre_p95_val": 0, "C300_descriptivo_vecino_de_la_misma_clase_%": 12.857142857142856, "C_descriptivo_vecino_de_la_misma_clase_%": 24.285714285714285}

## Problemas detectados
- El mejor checkpoint por validación (600) no coincide con el mejor por sensibilidad ligera (400).

## Limitaciones
- **E26 (SDXL) frente a C_v3 (SD 1.5 DPO):** la ε-MSE de val no es comparable entre modelos base (otro VAE y otra resolución); solo selecciona el checkpoint. La comparación se hace con kNN-HOG, diversidad, color, SSCD y la evaluación ciega (notebook 26h).
- Las fotos de train miden 244 px y se escalan a 768 px; SDXL recibe original_size = 244 en entrenamiento y 768 en generación.
- **Val v3.1 = 22 piezas (75 imágenes):** las métricas globales tienen IC amplios; las métricas por clase (1–5 piezas) son solo descriptivas.
- La ε-MSE y la prueba de sensibilidad no miden calidad visual ni fidelidad al motivo; revisar `mosaicos/`.
- Val por clase con 8–18 imágenes y pocos grupos independientes: tendencias orientativas.
- Test no se ha usado en entrenamiento, selección ni evaluación.
