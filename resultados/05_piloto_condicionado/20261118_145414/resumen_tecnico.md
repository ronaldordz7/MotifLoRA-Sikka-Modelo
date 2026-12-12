# Resumen técnico · 20261118_145414 (piloto)

- Estado: **completado**
- Actualizaciones: 300 · épocas completas: 1 · tiempo: 583.1 s · 1.258 s/actualización
- VRAM pico: 2.188 GiB asignada / 3.098 GiB reservada · RAM disponible mínima: 3.15 GiB · RSS máx: 2.62 GiB
- Gradientes: mediana de norma 0.0301, máx 0.0644, 0 recortadas, 0 descartadas por overflow
- Validación (ε-MSE determinista): upstream 0.16898 → mejor 0.16569 (-1.95 %) en el paso 300 · final 0.16569 (-1.95 %)
- Cambio de validación por clase (final vs upstream, %): {'burung': -1.79, 'manu_ata_bian': -2.01, 'medeng_laa_waler': -2.57, 'medeng_talin': -1.48, 'medeng_turan_rua': -2.59, 'ruha': -1.33, 'sese_weor': -2.08}
- Adaptador usado en las muestras: paso 300 → /home/ronaldo/modelos/generativos/lora/piloto_lora_condicionado/20261118_145414/mejor

## Problemas detectados
- Ninguno automático.

## Limitaciones
- La pérdida ε-MSE no mide calidad visual ni fidelidad al motivo; revisar `mosaicos/`.
- Validación por clase con 8–18 imágenes y 4–6 grupos independientes: tendencia orientativa.
- No se calculan FID/KID por categoría: con estas muestras no serían concluyentes.
- Test no se ha usado en entrenamiento ni en la selección del adaptador.
