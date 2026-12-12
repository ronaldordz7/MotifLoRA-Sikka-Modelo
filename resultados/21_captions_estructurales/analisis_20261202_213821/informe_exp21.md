# Experimento 21 · captions estructurales (v5) frente a C_v3 · informe

- **Entrenamiento:** RUN `20261202_195715`.
  - Adaptador en `lora/exp21_captions_estructurales/20261202_195715/` (checkpoints 100–600, `final`, `mejor` = paso 600).
- **Análisis:** RUN `20261202_213821`.
- **Comparación principal C1:**
  - C_v3 (paso 600) frente a E21 (paso 600);
  - prompts P_A, semillas 1000–1009, DPMSolver con 30 pasos, CFG 7,5 y 512 px;
  - las imágenes de ambos modelos se generaron en la misma ejecución.
- **Evaluación humana ciega:** pendiente. Las plantillas están vacías en `evaluacion_visual/`.

## Revisión visual de Claude

No son puntuaciones; son observaciones de los mosaicos `mosaicos/comparacion_*.png` y `galerias/`.

- **Hallazgo principal:** con la misma semilla, E21 reproduce casi imagen por imagen la composición, la paleta y la textura de C_v3. Los captions estructurales no cambiaron de forma apreciable lo que el modelo genera con P_A ni con P_E21.
- **medeng_laa_waler:**
  - sigue siendo una celosía de rombos alargados en columnas;
  - no aparecen los medallones ovalados grandes rellenos de ornamento de las fotos reales;
  - con P_SUB «LW_OVALOS», C_v3 produjo un óvalo en 2 de 5 semillas y E21 en ninguna.
- **medeng_talin:**
  - celosía de rombos de líneas gruesas, igual que en C_v3;
  - no se distinguen rosetas ni flores cruciformes en los cruces.
- **medeng_turan_rua:**
  - en 2 de 10 semillas (1000 y 1007) aparece un motivo central, pero en ambos modelos y con la misma composición: lo aporta la semilla, no los captions;
  - el resto son celosías.
- **sese_weor:**
  - no aparecen las grandes figuras angulares radiales con ganchos;
  - con la semilla 1003 hay figuras en X en ambos modelos.
- **Figurativas:**
  - conservan su calidad: aves, figuras humanas y ciervos reconocibles en ambos modelos, con composiciones casi idénticas.

## Métricas complementarias (P_A, 10 semillas; n pequeño, solo descriptivas)

| indicador | C_v3 | E21 | real |
|---|---|---|---|
| kNN-HOG geométricas (%) | 25,0 | 27,5 | — |
| kNN-HOG figurativas (%) | 46,7 | 53,3 | — |
| corr. geo-geo con la misma semilla (↓ = más diferenciación) | 0,582 | 0,607 | — |
| diversidad HOG geométricas | 0,583 | 0,615 | — |
| % púrpura geométricas | 32,5 | 35,3 | 6,1 |
| sensibilidad (acierto por imagen, val) | 58,7 % | 54,7 % | — |
| ε-MSE val (paso 600, condición P_A) | 0,16507 | 0,16511 | — |
| muestras sobre el umbral de memorización | 0 | 0 | — |

Las diferencias son del tamaño de una imagen en 10 (10 pp en kNN por clase) y no son concluyentes.

## Conclusión

Con este protocolo, los captions estructurales v5 **no mejoraron** las cuatro categorías geométricas:
- la similitud entre categorías no bajó;
- el sesgo púrpura se mantiene;
- las figurativas no empeoraron.

Hay una explicación probable que no se ha comprobado: con 600 actualizaciones, rank 8 y un único texto por pieza, el LoRA no llega a vincular las diferencias de texto con diferencias de estructura. El modelo se comporta como C_v3, dominado por la semilla y por un patrón medio de «celosía ikat».

Siguiente paso: la evaluación humana ciega de `evaluacion_visual/`. No se ha ejecutado ningún experimento adicional.
