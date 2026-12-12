# Resumen técnico · 20261127_144344 (entrenamiento)

- Estado: **completado**
- Actualizaciones: 600 · épocas completas: 2 · tiempo: 2387.3 s · 1.333 s/actualización
- VRAM pico entrenamiento: 2.188 GiB asignada / 3.154 GiB reservada · pico global 2.473 GiB
- RAM disponible mínima: 4.23 GiB · RSS máx: 4.5 GiB
- Gradientes: mediana 0.0298, máx 0.0606, 0 recortadas, 0 overflow
- Validación: upstream 0.16898 → mejor 0.16522 (-2.23 %) en el paso 600 · final 0.16522
- Mejor por sensibilidad ligera: paso 500 · igual presupuesto que B: paso 300
- Condición verificada en 2400 micro-pasos; hook attn2 y gradientes dependientes de la clase: OK

## Sensibilidad (val, diagnóstica)

| modelo | prompts | acierto/imagen % | acierto/config % | Δ rel % | rango medio | beneficio vs vacío % |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 28.4 | 19.6 | 0.1607 | 3.06 | 0.672 |
| B_nombres_300 | descriptivo | 37.9 | 24.3 | 0.1985 | 2.40 | 0.737 |
| C300_descriptivo | descriptivo | 62.1 | 35.4 | 0.3500 | 1.71 | 0.788 |
| C_descriptivo | descriptivo | 77.9 | 42.6 | 0.5247 | 1.40 | 0.996 |
| A_upstream | original | 16.8 | 14.9 | -0.0096 | 4.18 | 0.537 |
| B_nombres_300 | original | 27.4 | 18.4 | 0.0202 | 3.13 | 0.690 |

## Variación entre categorías (misma semilla; menor = más diferenciación)

| modelo | prompts | corr. entre categorías | fig-fig | geo-geo | fig-geo | corr. entre semillas |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 0.375 | 0.366 | 0.427 | 0.352 | 0.014 |
| A_upstream | original | 0.464 | 0.629 | 0.403 | 0.453 | 0.006 |
| B_nombres_300 | descriptivo | 0.610 | 0.671 | 0.650 | 0.576 | -0.002 |
| B_nombres_300 | original | 0.817 | 0.828 | 0.797 | 0.824 | 0.007 |
| C300_descriptivo | descriptivo | 0.560 | 0.663 | 0.578 | 0.525 | 0.007 |
| C_descriptivo | descriptivo | 0.547 | 0.636 | 0.591 | 0.502 | 0.015 |
| C_descriptivo | original | 0.853 | 0.861 | 0.868 | 0.843 | 0.011 |

## Memorización
- {"corr_vecino_val_real_mediana": 0.25204959511756897, "corr_vecino_val_real_p95": 0.572972297668457, "B_nombres_300_corr_vecino_mediana": 0.08872584998607635, "C300_descriptivo_corr_vecino_mediana": 0.08774929493665695, "C_descriptivo_corr_vecino_mediana": 0.11334195733070374, "B_nombres_300_corr_vecino_max": 0.17637178301811218, "C300_descriptivo_corr_vecino_max": 0.1800719052553177, "C_descriptivo_corr_vecino_max": 0.1920347660779953, "B_nombres_300_muestras_sobre_p95_val": 0, "C300_descriptivo_muestras_sobre_p95_val": 0, "C_descriptivo_muestras_sobre_p95_val": 0, "B_nombres_300_vecino_de_la_misma_clase_%": 20.0, "C300_descriptivo_vecino_de_la_misma_clase_%": 14.285714285714285, "C_descriptivo_vecino_de_la_misma_clase_%": 20.0}

## Problemas detectados
- El mejor checkpoint por validación (600) no coincide con el mejor por sensibilidad ligera (500).

## Limitaciones
- **C tiene 600 actualizaciones y B 300**: una mejora de C frente a B no se puede atribuir solo a las descripciones. La comparación a igual presupuesto es **B vs C300**.
- B se entrenó con nombres y aquí se evalúa con prompts descriptivos (comparación principal) y con sus prompts originales (experimento adicional).
- La ε-MSE y la prueba de sensibilidad no miden calidad visual ni fidelidad al motivo; revisar `mosaicos/`.
- Val por clase con 8–18 imágenes y pocos grupos independientes: tendencias orientativas.
- Test no se ha usado en entrenamiento, selección ni evaluación.
