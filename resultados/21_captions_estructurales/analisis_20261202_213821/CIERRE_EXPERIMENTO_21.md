# Cierre del experimento 21 · captions estructurales (E21)

**Fecha de cierre:** 2026-12-02 · **decisión del usuario:**
- **C_v3 sigue siendo la línea base principal**;
- E21 queda como experimento exploratorio documentado.

## Conclusiones

Comparación C1: C_v3 frente a E21, ambos en el paso 600, con P_A, las semillas 1000–1009 y el mismo muestreador.

1. **Geométricas:** E21 no consiguió mejorar claramente las cuatro categorías geométricas. Con la misma semilla, reproduce casi imagen por imagen la composición de C_v3:
   - laa_waler sin medallones ovalados;
   - talin sin rosetas ni flores cruciformes reconocibles;
   - el rombo central de turan_rua solo con 2 semillas, y en ambos modelos;
   - sese_weor sin figuras angulares radiales.
2. **Pérdida de validación:** prácticamente idéntica. ε-MSE de val v3.1 (condición P_A) en el paso 600: 0,16507 en C_v3 y 0,16511 en E21.
3. **Sensibilidad al condicionamiento:** no aumentó. Acierto por imagen en val: 58,7 % en C_v3 y 54,7 % en E21.
4. **Sesgo púrpura:** persistió. En las geométricas, 32,5 % en C_v3 y 35,3 % en E21, frente al 6,1 % de las fotos reales.
5. **Figurativas:** conservaron su calidad. Aves, figuras humanas y ciervos se reconocen en ambos modelos.
6. **Memorización:** no se detectaron copias de imágenes de entrenamiento con el procedimiento aplicado. Ninguna muestra supera el p95 de la correlación entre val real y train.
7. **kNN-HOG y diversidad:** las diferencias son del orden de una imagen de cada 10. **No se presentan como mejoras demostradas.**

La correlación geo-geo con la misma semilla tampoco bajó: 0,582 en C_v3 y 0,607 en E21.

## Qué se conserva, sin cambios

- **Captions:** v1 a v5 en `captions_exp21/` y en `resultados/captions_estructurales*/`.
- **Adaptador:** `lora/exp21_captions_estructurales/20261202_195715/` (checkpoints 100–600, `final`, `mejor`).
- **Resultados del entrenamiento:** `resultados/exp21_entrenamiento_captions/20261202_195715/`.
- **Análisis:** esta carpeta.

**Evaluación visual ciega**, pendiente de las calificaciones del usuario:
- `evaluacion_visual/plantilla_por_imagen.csv`: 140 imágenes, 10 de C_v3 y 10 de E21 por cada una de las 7 clases, todas las generadas con P_A;
- `evaluacion_visual/mosaicos_ciegos/`.

`evaluacion_visual/clave_cegado.csv` contiene la correspondencia entre imágenes y modelos. **No se consulta ni se muestra hasta que el usuario termine de calificar.**
