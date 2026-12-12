# Resumen técnico · E22 muestreo por pieza (α = 0,5) · 20261208_212933 (entrenamiento)

- Calendario E22_a05 (SHA 163745d2…) · equivalencia del control de aleatoriedad: True
- Estado: **completado**
- Actualizaciones: 600 · épocas completas: 2 · tiempo: 2071.7 s · 1.292 s/actualización
- VRAM pico entrenamiento: 2.188 GiB asignada / 3.154 GiB reservada · pico global 3.135 GiB
- RAM disponible mínima: 2.51 GiB · RSS máx: 5.0 GiB
- Gradientes: mediana 0.0297, máx 0.0587, 0 recortadas, 0 overflow
- Validación: upstream 0.16946 → mejor 0.16513 (-2.55 %) en el paso 600 · final 0.16513
- Mejor por sensibilidad ligera: paso 600 · igual presupuesto que B: paso 300
- Condición verificada en 2400 micro-pasos; hook attn2 y gradientes dependientes de la clase: OK

## Sensibilidad (val, diagnóstica)

| modelo | prompts | acierto/imagen % | acierto/config % | Δ rel % | rango medio | beneficio vs vacío % |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 34.7 | 19.8 | 0.1391 | 3.19 | 0.734 |
| C_original | descriptivo | 58.7 | 37.2 | 0.4126 | 1.89 | 0.983 |
| C300_descriptivo | descriptivo | 52.0 | 28.2 | 0.2747 | 2.11 | 0.874 |
| C_descriptivo | descriptivo | 60.0 | 35.3 | 0.4428 | 1.77 | 0.965 |
| A_upstream | original | 5.3 | 12.3 | -0.0122 | 4.16 | 0.611 |
| C_original | original | 10.7 | 13.2 | 0.0092 | 4.43 | 0.715 |

## Variación entre categorías (misma semilla; menor = más diferenciación)

| modelo | prompts | corr. entre categorías | fig-fig | geo-geo | fig-geo | corr. entre semillas |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 0.346 | 0.343 | 0.379 | 0.330 | 0.004 |
| A_upstream | original | 0.464 | 0.629 | 0.403 | 0.453 | 0.006 |
| C300_descriptivo | descriptivo | 0.585 | 0.645 | 0.631 | 0.547 | 0.006 |
| C_descriptivo | descriptivo | 0.512 | 0.623 | 0.527 | 0.477 | 0.013 |
| C_descriptivo | original | 0.750 | 0.715 | 0.802 | 0.733 | 0.005 |
| C_original | descriptivo | 0.556 | 0.647 | 0.580 | 0.522 | 0.012 |
| C_original | original | 0.853 | 0.861 | 0.868 | 0.843 | 0.011 |

## Memorización
- {"corr_vecino_val_real_mediana": 0.19394458830356598, "corr_vecino_val_real_p95": 0.2946394979953766, "C300_descriptivo_corr_vecino_mediana": 0.09364751353859901, "C_descriptivo_corr_vecino_mediana": 0.1025373637676239, "C_original_corr_vecino_mediana": 0.11281932890415192, "C300_descriptivo_corr_vecino_max": 0.2097671627998352, "C_descriptivo_corr_vecino_max": 0.21679185330867767, "C_original_corr_vecino_max": 0.19426533579826355, "C300_descriptivo_muestras_sobre_p95_val": 0, "C_descriptivo_muestras_sobre_p95_val": 0, "C_original_muestras_sobre_p95_val": 0, "C300_descriptivo_vecino_de_la_misma_clase_%": 25.71428571428571, "C_descriptivo_vecino_de_la_misma_clase_%": 30.0, "C_original_vecino_de_la_misma_clase_%": 24.285714285714285}

## Problemas detectados
- Ninguno automático.

## Limitaciones
- En este notebook «C» designa al LoRA E22 (prefijo heredado del 19). La comparación con C_v3 se hace en el 22h.
- **E22/C frente a C original:** C original se entrenó con fotos que ahora están en val v3.1, así que sus métricas de val están sesgadas a su favor. Solo se comparan visualmente.
- **Val v3.1 = 22 piezas (75 imágenes):** las métricas globales tienen IC amplios; las métricas por clase (1–5 piezas) son solo descriptivas.
- La ε-MSE y la prueba de sensibilidad no miden calidad visual ni fidelidad al motivo; revisar `mosaicos/`.
- Val por clase con 8–18 imágenes y pocos grupos independientes: tendencias orientativas.
- Test no se ha usado en entrenamiento, selección ni evaluación.
