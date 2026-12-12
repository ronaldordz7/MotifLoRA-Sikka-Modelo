# Resumen técnico · 20261129_201632 (entrenamiento)

- Estado: **completado**
- Actualizaciones: 600 · épocas completas: 2 · tiempo: 1951.0 s · 1.207 s/actualización
- VRAM pico entrenamiento: 2.188 GiB asignada / 3.154 GiB reservada · pico global 3.135 GiB
- RAM disponible mínima: 4.04 GiB · RSS máx: 5.0 GiB
- Gradientes: mediana 0.0295, máx 0.0541, 0 recortadas, 0 overflow
- Validación: upstream 0.16946 → mejor 0.16507 (-2.59 %) en el paso 600 · final 0.16507
- Mejor por sensibilidad ligera: paso 600 · igual presupuesto que B: paso 300
- Condición verificada en 2400 micro-pasos; hook attn2 y gradientes dependientes de la clase: OK

## Sensibilidad (val, diagnóstica)

| modelo | prompts | acierto/imagen % | acierto/config % | Δ rel % | rango medio | beneficio vs vacío % |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 34.7 | 19.8 | 0.1391 | 3.19 | 0.734 |
| C_original | descriptivo | 58.7 | 37.2 | 0.4126 | 1.89 | 0.983 |
| C300_descriptivo | descriptivo | 46.7 | 27.5 | 0.2599 | 2.33 | 0.896 |
| C_descriptivo | descriptivo | 58.7 | 35.5 | 0.4242 | 1.97 | 1.076 |
| A_upstream | original | 5.3 | 12.3 | -0.0122 | 4.16 | 0.611 |
| C_original | original | 10.7 | 13.2 | 0.0092 | 4.43 | 0.715 |

## Variación entre categorías (misma semilla; menor = más diferenciación)

| modelo | prompts | corr. entre categorías | fig-fig | geo-geo | fig-geo | corr. entre semillas |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 0.346 | 0.343 | 0.379 | 0.330 | 0.004 |
| A_upstream | original | 0.464 | 0.629 | 0.403 | 0.453 | 0.006 |
| C300_descriptivo | descriptivo | 0.516 | 0.578 | 0.564 | 0.477 | 0.005 |
| C_descriptivo | descriptivo | 0.545 | 0.621 | 0.582 | 0.507 | 0.013 |
| C_descriptivo | original | 0.824 | 0.799 | 0.841 | 0.823 | -0.003 |
| C_original | descriptivo | 0.556 | 0.647 | 0.580 | 0.522 | 0.012 |
| C_original | original | 0.853 | 0.861 | 0.868 | 0.843 | 0.011 |

## Memorización
- {"corr_vecino_val_real_mediana": 0.19394458830356598, "corr_vecino_val_real_p95": 0.2946394979953766, "C300_descriptivo_corr_vecino_mediana": 0.09411118924617767, "C_descriptivo_corr_vecino_mediana": 0.11040137335658073, "C_original_corr_vecino_mediana": 0.11281932890415192, "C300_descriptivo_corr_vecino_max": 0.22885340452194214, "C_descriptivo_corr_vecino_max": 0.20573389530181885, "C_original_corr_vecino_max": 0.19426533579826355, "C300_descriptivo_muestras_sobre_p95_val": 0, "C_descriptivo_muestras_sobre_p95_val": 0, "C_original_muestras_sobre_p95_val": 0, "C300_descriptivo_vecino_de_la_misma_clase_%": 27.142857142857142, "C_descriptivo_vecino_de_la_misma_clase_%": 25.71428571428571, "C_original_vecino_de_la_misma_clase_%": 24.285714285714285}

## Problemas detectados
- Ninguno automático.

## Limitaciones
- **C_v3 frente a C original:** C original se entrenó con fotos que ahora están en val v3.1, así que sus métricas de val están sesgadas a su favor. Solo se comparan visualmente.
- **Val v3.1 = 22 piezas (75 imágenes):** las métricas globales tienen IC amplios; las métricas por clase (1–5 piezas) son solo descriptivas.
- La ε-MSE y la prueba de sensibilidad no miden calidad visual ni fidelidad al motivo; revisar `mosaicos/`.
- Val por clase con 8–18 imágenes y pocos grupos independientes: tendencias orientativas.
- Test no se ha usado en entrenamiento, selección ni evaluación.

---
## Revisión de Claude (29/11/2026), añadida tras la ejecución
- **Checkpoint seleccionado:** paso 600, mínima ε-MSE global en val v3.1 (0,16507; upstream 0,16946). La pérdida de val bajó de forma monótona en todos los checkpoints y no hay señal de sobreajuste: la brecha con train_det se mantiene en ~0,003.
- **Reproducibilidad de C original frente al 11:** diferencia media de 2,4 y máxima de 13,5 (0–255). No es una reproducción exacta. La causa probable es que aquí se generan 10 semillas en un solo lote (en el 11, lotes de 5), y fp16 no es determinista entre tamaños de lote. Las composiciones coinciden; no afecta a C_v3.
- **Revisión visual** (`mosaicos/rejilla_categorias_C_descriptivo.png`, 70 imágenes, sin selección): ciervos (ruha) en 10/10 y figuras humanas en ~9/10; aves reconocibles en ~6/10. Las 4 geométricas siguen siendo celosías de rombos y zigzag muy parecidas entre sí (corr. geo-geo 0,58). Hay un rombo central esporádico en turan_rua (s1000, s1007) y ningún medallón ovalado ni figura angular de sese_weor. Persiste el sesgo de color púrpura y granate.
- **Frente a C original** (comparación visual, misma semilla): calidad y estilo prácticamente equivalentes, con los mismos fallos geométricos. No se ve ninguna diferencia sistemática.
- La etiqueta larga de C original se solapa con la del C300 en `comparacion_modelos_s1000.png` (solo cosmético).
