# Resumen técnico · 20261127_185636 (entrenamiento)

- Estado: **completado**
- Actualizaciones: 300 · tiempo 1099.2 s · 1.195 s/actualización
- Entrenables: 5376 parámetros (7 × 768); CLIP, U-Net y LoRA C idénticos a sus archivos (196 + 686 tensores)
- VRAM pico entrenamiento 2.551 GiB asignada / 3.391 reservada · pico global 2.841 GiB
- RAM disponible mínima 3.95 GiB · RSS máx 5.3 GiB
- Gradiente (tras unscale) mediana 0.00180, máx 0.00872; overflow 0; Δ medio por actualización 0.0054
- Validación: C 0.16522 · D0 0.16523 · D mejor 0.16516 (paso 250, -0.04 % vs C) · D final 0.16516
- Mejor por sensibilidad ligera: paso 300
- kNN-HOG en val real (techo): 69.5 %

## Sensibilidad (val, diagnóstica)

| modelo | acierto/imagen % (IC95) | acierto/config % | geo entre geo % | Δ rel % | rango | acierto geométricas % | acierto figurativas % |
|---|---|---|---|---|---|---|---|
| A_upstream | 28.4 (18–39) | 19.6 | 31.0 | 0.161 | 3.06 | 20.7 | 40.5 |
| B_nombres_300 | 37.9 (27–49) | 24.3 | 36.2 | 0.198 | 2.40 | 24.1 | 59.5 |
| C_descriptivo | 77.9 (69–86) | 42.6 | 75.9 | 0.525 | 1.40 | 67.2 | 94.6 |
| D0_tokens_ini | 70.5 (60–81) | 39.2 | 72.4 | 0.504 | 1.51 | 56.9 | 91.9 |
| D_tokens | 80.0 (71–88) | 43.4 | 79.3 | 0.636 | 1.29 | 77.6 | 83.8 |

## Imagen (orientativo)

| modelo | kNN-HOG % | geométricas % | geo objetivo % | figurativas % | cos centroides geo (real -0.215) | corr gris geo-geo | diversidad HOG |
|---|---|---|---|---|---|---|---|
| A_upstream | 22.9 | 20.0 | 6.7 | 26.7 | 0.502 | 0.427 | 0.834 |
| B_nombres_300 | 17.1 | 20.0 | 13.3 | 13.3 | 0.867 | 0.650 | 0.680 |
| C_descriptivo | 31.4 | 30.0 | 20.0 | 33.3 | 0.779 | 0.591 | 0.668 |
| D0_tokens_ini | 37.1 | 40.0 | 26.7 | 33.3 | 0.760 | 0.580 | 0.673 |
| D_tokens | 31.4 | 30.0 | 13.3 | 33.3 | 0.731 | 0.535 | 0.686 |

## Problemas detectados
- Mejor por validación (250) ≠ mejor por sensibilidad ligera (300).

## Limitaciones
- D reutiliza el LoRA C: mide el beneficio **incremental** de los tokens, no un entrenamiento desde cero.
- La ε-MSE y la sensibilidad son diagnósticas; el kNN-HOG tiene brecha de dominio foto ↔ generación. La fidelidad estructural se juzga en `mosaicos/`.
- Val por clase con 8–18 imágenes; 5 semillas por clase en generación: tendencias orientativas.
- Test no se ha usado.
