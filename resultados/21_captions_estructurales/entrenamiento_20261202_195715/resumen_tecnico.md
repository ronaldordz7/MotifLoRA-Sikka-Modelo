# Resumen técnico · 20261202_195715 (entrenamiento)

- Estado: **completado**
- Actualizaciones: 600 · épocas completas: 2 · tiempo: 2129.9 s · 1.321 s/actualización
- VRAM pico entrenamiento: 2.199 GiB asignada / 3.168 GiB reservada · pico global 3.146 GiB
- RAM disponible mínima: 3.86 GiB · RSS máx: 4.95 GiB
- Gradientes: mediana 0.0294, máx 0.0551, 0 recortadas, 0 overflow
- Validación: upstream 0.16946 → mejor 0.16511 (-2.57 %) en el paso 600 · final 0.16511
- Mejor por sensibilidad ligera: paso 600 · igual presupuesto que B: paso 300
- Condición verificada en 2400 micro-pasos; hook attn2 y gradientes dependientes de la clase: OK

## Sensibilidad (val, diagnóstica)

| modelo | prompts | acierto/imagen % | acierto/config % | Δ rel % | rango medio | beneficio vs vacío % |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 34.7 | 19.8 | 0.1391 | 3.19 | 0.734 |
| C_v3 | descriptivo | 58.7 | 35.5 | 0.4242 | 1.97 | 1.076 |
| C300_descriptivo | descriptivo | 44.0 | 26.8 | 0.2466 | 2.40 | 0.886 |
| C_descriptivo | descriptivo | 54.7 | 34.5 | 0.3475 | 2.27 | 1.001 |
| A_upstream | original | 5.3 | 12.3 | -0.0122 | 4.16 | 0.611 |
| C_v3 | original | 16.0 | 16.7 | 0.0114 | 4.11 | 0.825 |

## Variación entre categorías (misma semilla; menor = más diferenciación)

| modelo | prompts | corr. entre categorías | fig-fig | geo-geo | fig-geo | corr. entre semillas |
|---|---|---|---|---|---|---|
| A_upstream | descriptivo | 0.346 | 0.343 | 0.379 | 0.330 | 0.004 |
| A_upstream | original | 0.464 | 0.629 | 0.403 | 0.453 | 0.006 |
| C300_descriptivo | descriptivo | 0.524 | 0.578 | 0.570 | 0.488 | 0.005 |
| C_descriptivo | E21 | 0.565 | 0.640 | 0.581 | 0.539 | 0.012 |
| C_descriptivo | descriptivo | 0.572 | 0.640 | 0.607 | 0.538 | 0.010 |
| C_descriptivo | original | 0.826 | 0.807 | 0.833 | 0.828 | -0.004 |
| C_v3 | E21 | 0.551 | 0.621 | 0.580 | 0.519 | 0.014 |
| C_v3 | descriptivo | 0.545 | 0.621 | 0.582 | 0.507 | 0.013 |
| C_v3 | original | 0.824 | 0.799 | 0.841 | 0.823 | -0.003 |

## Memorización
- {"corr_vecino_val_real_mediana": 0.19394458830356598, "corr_vecino_val_real_p95": 0.2946394979953766, "C300_descriptivo_corr_vecino_mediana": 0.08845371752977371, "C_descriptivo_corr_vecino_mediana": 0.10593634471297264, "C_v3_corr_vecino_mediana": 0.11040137335658073, "C300_descriptivo_corr_vecino_max": 0.22050772607326508, "C_descriptivo_corr_vecino_max": 0.20977838337421417, "C_v3_corr_vecino_max": 0.20573389530181885, "C300_descriptivo_muestras_sobre_p95_val": 0, "C_descriptivo_muestras_sobre_p95_val": 0, "C_v3_muestras_sobre_p95_val": 0, "C300_descriptivo_vecino_de_la_misma_clase_%": 18.571428571428573, "C_descriptivo_vecino_de_la_misma_clase_%": 22.857142857142858, "C_v3_vecino_de_la_misma_clase_%": 25.71428571428571}

## Problemas detectados
- Ninguno automático.

## Limitaciones
- **Exp. 21 frente a C_v3:** la única variable es el texto de train, pero incluye también la mayor variedad de textos por clase. La ε-MSE de val usa P_A, que E21 solo vio en las figurativas: no es comparable como calidad. P_E21 y P_SUB favorecen a E21 por diseño. Ver protocolo_comparacion_exp21_v5.json (21g).
- **Captions v5 no verificados imagen a imagen por una persona** en la fecha de ejecución: v2 de Claude + reglas acordadas + propuestas de IA (ChatGPT) + decisiones de Claude K2, K3 y K5, aprobadas provisionalmente por el usuario (21f, 21g).
- **Val v3.1 = 22 piezas (75 imágenes):** las métricas globales tienen IC amplios; las métricas por clase (1–5 piezas) son solo descriptivas.
- La ε-MSE y la prueba de sensibilidad no miden calidad visual ni fidelidad al motivo; revisar `mosaicos/`.
- Val por clase con 8–18 imágenes y pocos grupos independientes: tendencias orientativas.
- Test no se ha usado en entrenamiento, selección ni evaluación.
