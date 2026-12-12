# Resumen técnico · 20261209_155938 (entrenamiento)

- Estado: **completado**
- Actualizaciones: 1200 · épocas completas: 5 · tiempo: 4073.1 s · 1.253 s/actualización
- VRAM pico entrenamiento: 2.188 GiB asignada / 3.154 GiB reservada · pico global 3.135 GiB
- RAM disponible mínima: 3.94 GiB · RSS máx: 4.98 GiB
- Gradientes: mediana 0.0297, máx 0.0626, 0 recortadas, 0 overflow
- Validación: upstream 0.16946 → mejor 0.16448 (-2.94 %) en el paso 1200 · final 0.16448
- Mejor por sensibilidad ligera: paso 1200 · réplica de C_v3 (mismo presupuesto): paso 600
- Condición verificada en 4800 micro-pasos; hook attn2 y gradientes dependientes de la clase: OK

## Sensibilidad (val, diagnóstica)

| modelo | prompts | acierto/imagen % | acierto/config % | Δ rel % | rango medio | beneficio vs vacío % |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 34.7 | 19.8 | 0.1391 | 3.19 | 0.734 |
| C_original | descriptivo | 58.7 | 37.2 | 0.4126 | 1.89 | 0.983 |
| C300_descriptivo | descriptivo | 58.7 | 36.0 | 0.4241 | 1.96 | 1.076 |
| C_descriptivo | descriptivo | 69.3 | 42.8 | 0.7068 | 1.49 | 1.387 |
| A_upstream | original | 5.3 | 12.3 | -0.0122 | 4.16 | 0.611 |
| C_original | original | 10.7 | 13.2 | 0.0092 | 4.43 | 0.715 |

## Variación entre categorías (misma semilla; menor = más diferenciación)

| modelo | prompts | corr. entre categorías | fig-fig | geo-geo | fig-geo | corr. entre semillas |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 0.346 | 0.343 | 0.379 | 0.330 | 0.004 |
| A_upstream | original | 0.464 | 0.629 | 0.403 | 0.453 | 0.006 |
| C300_descriptivo | descriptivo | 0.545 | 0.622 | 0.581 | 0.507 | 0.013 |
| C_descriptivo | descriptivo | 0.481 | 0.551 | 0.496 | 0.455 | 0.023 |
| C_descriptivo | original | 0.797 | 0.758 | 0.824 | 0.794 | -0.014 |
| C_original | descriptivo | 0.556 | 0.647 | 0.580 | 0.522 | 0.012 |
| C_original | original | 0.853 | 0.861 | 0.868 | 0.843 | 0.011 |

## Memorización
- {"corr_vecino_val_real_mediana": 0.19394458830356598, "corr_vecino_val_real_p95": 0.2946394979953766, "C300_descriptivo_corr_vecino_mediana": 0.11162912100553513, "C_descriptivo_corr_vecino_mediana": 0.1284266710281372, "C_original_corr_vecino_mediana": 0.11281932890415192, "C300_descriptivo_corr_vecino_max": 0.20585669577121735, "C_descriptivo_corr_vecino_max": 0.24889396131038666, "C_original_corr_vecino_max": 0.19426533579826355, "C300_descriptivo_muestras_sobre_p95_val": 0, "C_descriptivo_muestras_sobre_p95_val": 0, "C_original_muestras_sobre_p95_val": 0, "C300_descriptivo_vecino_de_la_misma_clase_%": 20.0, "C_descriptivo_vecino_de_la_misma_clase_%": 41.42857142857143, "C_original_vecino_de_la_misma_clase_%": 24.285714285714285}

## Problemas detectados
- Ninguno automático.

## Limitaciones
- **C_v3 frente a C original:** C original se entrenó con fotos que ahora están en val v3.1, así que sus métricas de val están sesgadas a su favor. Solo se comparan visualmente.
- **E23:** los pasos 1–600 repiten el entrenamiento de C_v3; la comparación con C_v3 (y la banda de ruido E23@600 − C_v3) se hace en el notebook 23h.
- **Val v3.1 = 22 piezas (75 imágenes):** las métricas globales tienen IC amplios; las métricas por clase (1–5 piezas) son solo descriptivas.
- La ε-MSE y la prueba de sensibilidad no miden calidad visual ni fidelidad al motivo; revisar `mosaicos/`.
- Val por clase con 8–18 imágenes y pocos grupos independientes: tendencias orientativas.
- Test no se ha usado en entrenamiento, selección ni evaluación.
