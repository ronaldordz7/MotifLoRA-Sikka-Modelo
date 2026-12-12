# Resumen técnico · 11 evaluación final · 20261129_143300

- Estado: **completado** · sin entrenamiento · GPU NVIDIA GeForce RTX 5060 Laptop GPU
- Protocolo congelado 2026-11-29T15:10:40 (SHA-256 `9f7263f01b138636…`); test evaluado **una sola vez** entre 2026-11-29T15:10:41 y 2026-11-29T15:33:12 (100 imágenes, sin grupos compartidos con train/val)
- Reproducibilidad: val C |Δ| vs 07 = 0.0e+00; sensibilidad máx |Δ| A 6.8e-05 · B 6.9e-05 · C 6.5e-05 · D 6.5e-05; muestras s1000–1004 dif. media máx (0–255): A 0.00 · B 0.00 · C 0.00 · D 0.00
- Adaptadores sin cambios (SHA-256 idénticos al inicio y al final)

## Métricas automáticas
### 1. Sensibilidad al condicionamiento (% imágenes reales cuya categoría da la menor pérdida) — NO es precisión visual
**Validación**
| modelo | acierto_imagen_% | IC95_lo | IC95_hi | acierto_geo_entre_geo_% | diferencia_rel_% |
|---|---|---|---|---|---|
| A | 28.4 | 17.5 | 39.4 | 31.0 | 0.2 |
| B | 37.9 | 26.9 | 49.5 | 36.2 | 0.2 |
| C | 77.9 | 69.4 | 85.7 | 75.9 | 0.5 |
| D | 80.0 | 70.5 | 88.4 | 79.3 | 0.6 |

**Test (uso único)**
| modelo | acierto_imagen_% | IC95_lo | IC95_hi | acierto_geo_entre_geo_% | diferencia_rel_% |
|---|---|---|---|---|---|
| A | 31.0 | 19.6 | 42.3 | 33.3 | 0.2 |
| B | 43.0 | 31.2 | 54.7 | 36.7 | 0.2 |
| C | 70.0 | 58.4 | 81.4 | 65.0 | 0.5 |
| D | 72.0 | 60.2 | 83.0 | 65.0 | 0.6 |

Por grupo (test):
| modelo | FIGURATIVAS | GEOMETRICAS |
|---|---|---|
| A | 32.5 | 30.0 |
| B | 57.5 | 33.3 |
| C | 92.5 | 55.0 |
| D | 90.0 | 60.0 |

### 2. Pérdida de predicción de ruido ε-MSE (condición correcta; menor = mejor)
| conjunto | modelo | eps_mse | IC95_lo | IC95_hi |
|---|---|---|---|---|
| val | A | 0.16898 | 0.16449 | 0.17332 |
| val | B | 0.16570 | 0.16135 | 0.17004 |
| val | C | 0.16522 | 0.16091 | 0.16955 |
| val | D | 0.16516 | 0.16085 | 0.16949 |
| test | A | 0.16683 | 0.16271 | 0.17128 |
| test | B | 0.16316 | 0.15898 | 0.16765 |
| test | C | 0.16256 | 0.15838 | 0.16703 |
| test | D | 0.16251 | 0.15831 | 0.16698 |

### 3. Imagen generada (70 por modelo: 7 categorías × 10 semillas)
| modelo | knn_acierto_% | knn_figurativas_% | knn_geometricas_% | color_hellinger_medio | diversidad_hog_media | corr_gris_entre_categorias_misma_semilla | nn_train_corr_max | %_sobre_umbral_memorizacion |
|---|---|---|---|---|---|---|---|---|
| A | 22.86 | 30.00 | 17.50 | 0.68 | 0.74 | 0.35 | 0.20 | 0.00 |
| B | 20.00 | 20.00 | 20.00 | 0.58 | 0.61 | 0.62 | 0.18 | 0.00 |
| C | 31.43 | 40.00 | 25.00 | 0.59 | 0.63 | 0.56 | 0.19 | 0.00 |
| D | 32.86 | 36.67 | 30.00 | 0.54 | 0.64 | 0.54 | 0.19 | 0.00 |

Referencias: kNN-HOG en fotos reales val 69.5 % · test 76.0 %; color val real 0.27; diversidad real 0.81; umbral memorización (p99 val real→train) 0.632 (test real p99 0.781).

kNN-HOG por categoría (% de 10):
| clase | A | B | C | D |
|---|---|---|---|---|
| burung | 0 | 0 | 20 | 20 |
| manu_ata_bian | 70 | 60 | 90 | 90 |
| medeng_laa_waler | 20 | 40 | 50 | 40 |
| medeng_talin | 40 | 40 | 50 | 60 |
| medeng_turan_rua | 10 | 0 | 0 | 10 |
| ruha | 20 | 0 | 10 | 0 |
| sese_weor | 0 | 0 | 0 | 10 |

### 4. Rendimiento
| modelo | s_por_imagen_lote5 | s_imagen_lote1_media | vram_pico_gib |
|---|---|---|---|
| A | 2.92 | nan | 2.53 |
| B | 3.07 | nan | 2.53 |
| C | 3.07 | 3.55 | 2.53 |
| D | 3.07 | nan | 2.53 |

## Limitaciones
- La sensibilidad mide condicionamiento en la tarea de eliminar ruido, no si la imagen generada es correcta.
- kNN-HOG: descriptores de bordes; brecha foto↔generación; techo < 100 %. 10 imágenes por categoría y modelo → ±15 pt por categoría.
- Test tiene 10–17 imágenes por categoría y 7–8 fuentes independientes: intervalos amplios por categoría.
- B, C y D comparten la U-Net DPO; D reutiliza el LoRA C (mide el aporte incremental de los tokens).

---

## Revisión visual (Claude, 29/11/2026) — separada de las métricas automáticas
Un solo revisor y sin ocultar el modelo: es un juicio cualitativo, no una métrica. Se revisaron `presentacion/galeria_C_completa.png` (70 imágenes de C sin seleccionar), `comparacion_ABCD_s1000.png`, `C_limitaciones_geometricas.png` y los mosaicos por categoría.

**Figurativas (C):**
- `ruha`: hay un ciervo con astas reconocible en prácticamente las 10 semillas.
- `manu_ata_bian`: hay figuras humanas frontales con brazos levantados en la mayoría (≈ 7 de 10).
- `burung`: es la más débil; hay aves reconocibles en aproximadamente la mitad, y en el resto aparecen formas vegetales o mezcladas.
- La textura de tejido ikat y la paleta oscura con trama clara se reproducen de forma consistente.

**Geométricas (C):**
- Las cuatro categorías se resuelven sobre todo como celosías de rombos o zigzags parecidas entre sí.
- No aparecen los medallones ovalados de `medeng_laa_waler` ni las figuras angulares de `sese_weor`.
- `medeng_turan_rua` muestra un ornamento radial centrado de forma esporádica (p. ej. s1001).
- `medeng_talin` es la más cercana a su referencia (celosía).
- Hay un sesgo de color hacia púrpura/rosa que apenas existe en las fotos reales; concuerda con la distancia de color de 0,59 frente a 0,27 entre fotos reales.

**Comparación entre modelos (misma semilla):**
- A genera ikat genérico multicolor, sin el estilo de Sikka.
- B aprende la textura, pero produce la misma celosía para las 7 categorías.
- C y D generan figuras claras en las figurativas. D se diferencia de C sobre todo en algunas geométricas (p. ej. `sese_weor` s1000), sin un patrón sistemático.

**Discrepancia con las métricas automáticas:** kNN-HOG asigna a C solo un 10 % de acierto en `ruha` y un 20 % en `burung`, aunque los ciervos y las aves son visibles. El descriptor de contornos, entrenado con fotos, no reconoce bien las figuras generadas (brecha de dominio). Por eso kNN-HOG **no debe presentarse como precisión visual**: es un indicador conservador.

**Memorización:** ninguna de las 280 imágenes generadas supera el umbral. Las más parecidas a train (`mosaicos/memorizacion_C_top6.png`) tienen una correlación de 0,19 como máximo, muy por debajo de la que tienen entre sí las fotos reales independientes (p99 de 0,63).

**Conclusión:** C es el modelo de demostración. Genera motivos figurativos condicionados por la categoría y con estilo Sikka (sensibilidad en test del 70 % frente al 31 % del modelo base). Su limitación documentada es la estructura específica de las categorías geométricas. D no supera a C de forma significativa (72 % frente a 70 % en test, con IC solapados) y añade complejidad (tokens nuevos), así que se mantiene C.
