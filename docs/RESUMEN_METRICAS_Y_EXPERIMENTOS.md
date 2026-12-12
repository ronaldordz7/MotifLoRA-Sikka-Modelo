# Resumen de métricas y experimentos: MotifLoRA-Sikka

Documento de apoyo a `INFORME_INTEGRAL_MOTIFLORA_SIKKA.md`, con fecha de 4 de diciembre de 2026.

Convenciones:
- `<PROYECTO>` es el repositorio de investigación.
- `<MODELOS>` es la carpeta de pesos y resultados. Las rutas `resultados/…` y `lora/…` son relativas a `<MODELOS>`.
- El registro completo, con **56 ejecuciones**, está en `<PROYECTO>/REGISTRO_EXPERIMENTOS.md`, que se genera desde `notebooks_ejecutados/registro_experimentos.json`.

## 1. Tabla cronológica de experimentos

| # | Etapa | Fecha (RUN_ID) | Estado | Resultado principal | Evidencia |
|---|---|---|---|---|---|
| 00 | Exploración del conjunto | 2026-11 | **Incompleto** (2/9 celdas) | 1149 filas duplicadas; 3711 únicas | `<PROYECTO>/resultados_exploracion_sikka/` |
| 01 | Preparación del conjunto | 2026-11 | Ejecutado | Depuración y partición 80/10/10 por grupo | `<PROYECTO>/resultados_preparacion_sikka/` |
| 02 | Smoke test LoRA | 20261118_100854 | Ejecutado | LoRA viable en 8 GB; se abandona el DDPM propio | `resultados/smoke_test/20261118_100854/` |
| 03 | Resolución 256 frente a 512 | 20261118_105218 | Ejecutado (sin notebook guardado) | 512 px: 1,274 s/act., 1,93 GiB | `resultados/comparacion_resoluciones/20261118_105218/comparacion_final.json` |
| 04 | Selección de clases y *augmentation* | 20261118_134028 | Ejecutado | 7 clases; manifiesto v2 874/95/100 | `<PROYECTO>/resultados_seleccion_augmentation/20261118_134028/` |
| 05 | Piloto B (nombres) | 20261118_145414 | Ejecutado (1 validación incompleta) | ε-MSE −1,95 % | `resultados/piloto_lora_condicionado/20261118_145414/` |
| 06 | Diagnóstico del condicionamiento | 20261118_152223 | Ejecutado | Los nombres no condicionan (B 27,4 %, corr. 0,82) | `resultados/diagnostico_condicionamiento/20261118_152223/` |
| 07 | Modelo C (descripciones) | 20261127_144344 | Ejecutado | Sensibilidad 77,9 % (v2) | `resultados/piloto_prompts_descriptivos/20261127_144344/` |
| 08 | Modelo D (tokens) | 20261127_185636 | Ejecutado | 80,0 % (dentro del IC); no adoptado | `resultados/motiflora_tokens_clase/20261127_185636/` |
| 09 | Diagnóstico del *augmentation* | 20261129_141450 | Ejecutado | Efecto −0,005 (insignificante); no se hace el nb 10 | `resultados/diagnostico_augmentation/20261129_141450/` |
| 10 | Reentrenar con otro *augmentation* | — | **No ejecutado** (decisión) | — | — |
| 11 | Evaluación en test (histórica) | 20261129_143300 | Ejecutado; **test contaminado** | C 70,0 % en test; kNN 31,4 % | `resultados/evaluacion_final/20261129_143300/` |
| 11b | Validación visual | 20261129_160055 | Ejecutado; plantilla humana vacía | Sensibilidad por clase | `resultados/validacion_visual/20261129_160055/` |
| 13 | Novedad (8 detectores) | 20261129_162032 | Ejecutado; **detectores no fiables** | 0/70, pero con TPR ≈ 0 | `resultados/evaluacion_novedad/20261129_162032/` |
| 13b | Novedad alineada | 20261129_163358 | Ejecutado (referencia) | 0/70; AUC 1,000; primeras fugas | `resultados/evaluacion_novedad_alineada/20261129_163358/` |
| 14 | Auditoría SSCD | 20261129_164733 | Ejecutado | 0/70; TPR 97–100 %; 93 pares val–train | `resultados/auditoria_independencia/20261129_164733/` |
| 14b | Validación auditada | 20261129_165700 | Ejecutado | C: 75,4 % estricta | `resultados/validacion_auditada/20261129_165700/` |
| 15 | Reagrupación por pieza | 20261129_170342 | Ejecutado | 1614 pares; 378 componentes | `resultados/reagrupacion_pieza/20261129_170342/` |
| 15b | Manifiesto v3 | 20261129_170901 | Ejecutado | 296 piezas; test–train 46 confirmadas | `resultados/manifiesto_v3/20261129_170901/` |
| 16 | Manifiesto v3 «definitivo» | 20261129_172136 | Ejecutado; **declarado NO APTO** | val todavía contaminada | `resultados/manifiesto_v3_definitivo/20261129_172136/` |
| 17 | Revisión de traspasos (2 rondas) | 20261129 | Ejecutado | 25 traspasos | registro, nb 17 |
| 18 / 18b | Manifiesto v3.1 | 20261129_195108 | Ejecutado (3 fallidas previas) | train 804/230; val 75/22 | `resultados/manifiesto_v3_1/20261129_195108/` |
| **19** | **Línea base C_v3** | **20261129_201632** | Ejecutado (2 validaciones fallidas previas) | **58,7 % en v3.1; ε-MSE 0,16507** | `resultados/linea_base_c_v3/20261129_201632/` |
| 20 | Prompts estructurales | 20261202_115539 | Ejecutado (2 fallidas) | Ninguna variante cumple el criterio | `resultados/diagnostico_prompts_estructurales/20261202_115539/` |
| 21a–g | Auditoría y captions | 20261202 | Ejecutado | 80 captions; **no verificadas** una a una | `captions_exp21/` |
| 21 | E21 (captions) | 20261202_195715 | Ejecutado | 54,7 %; ε-MSE 0,16511 | `resultados/exp21_entrenamiento_captions/20261202_195715/` |
| 21h | E21 frente a C_v3 | 20261202_213821 | Ejecutado | E21 no mejora; C_v3 se mantiene | `resultados/exp21_analisis/20261202_213821/` |
| 21i | Material de evaluación ciega | 20261202_222327 | Preparado; **calificaciones pendientes** | 140 imágenes | `resultados/exp21_evaluacion_ciega/20261202_222327/` |
| 22a | Diagnóstico de muestreo por pieza | 20261202_221621 | Ejecutado (diagnóstico) | α = 0,5: 200,5 piezas efectivas | `resultados/diagnostico_muestreo_pieza/20261202_221621/` |
| E22 | Entrenamiento con muestreo por pieza | — | **Preparado y aplazado** | — | `PROPUESTA_EXPERIMENTO_22.md` |
| E23 | 1200 actualizaciones desde cero | — | **Solo propuesta** | — | `resultados/propuesta_exp23_y_alternativas/20261202_223500/PROPUESTA.md` |
| 24 | img2img con plantillas | 20261202_225046 | Ejecutado | s = 0,80: estructura conservada, púrpura 3,3 % | `resultados/img2img_plantillas/20261202_225046/` |
| app_demo | App Gradio (modelo C) | 20261129 | Ejecutado | 3,5 s/imagen | `resultados/demo_app/20261129/` |
| informe_dataset | Informe del conjunto | — | **Incompleto** (6/11) | — | `<PROYECTO>/resultados_informe_dataset/` |
| Kantu | Integración FastAPI + Vercel | 2026-12-03/04 | Ejecutado (prototipo) | Reproducción exacta; 3,3–3,8 s/imagen; demo por túnel (ya cerrada) | repo Kantu Textiles, `docs/INTEGRACION_MODELO.md` |

**Recuento:**
- 32 etapas ejecutadas, contando las 21a–g como una, más la integración en Kantu;
- 2 incompletas (00 e informe_dataset);
- 4 no ejecutadas: nb 10 (decisión), nb 12 (no existe), E22 (aplazado) y E23 (propuesta).

## 2. Tabla de métricas por modelo

| Métrica | A (upstream) | B | C | D | **C_v3** | E21 | Guiada C_v3 s = 0,80 |
|---|---|---|---|---|---|---|---|
| ε-MSE val v2 | 0,16898 | 0,16569 | 0,16522 | 0,16516 | — | — | — |
| ε-MSE val v3.1 | 0,16946 | — | — | — | **0,16507** | 0,16511 | — |
| Sensibilidad val v2 (descr.) | 28,4 % | 37,9 % | 77,9 % | 80,0 % | — | — | — |
| Sensibilidad val v3.1 | 34,7 % | — | 58,7 %* | — | **58,7 %** | 54,7 % | — |
| Sensibilidad en test histórico† | 31,0 % | 43,0 % | 70,0 % | 72,0 % | — | — | — |
| kNN-HOG global | 22,86 %† | 20,00 %† | 31,43 %† | 32,86 %† | 34,3 % | — | 42 % |
| kNN-HOG geo / fig | — | — | — | — | 25,0 / 46,7 % | 27,5 / 53,3 % | — |
| Corr. entre categorías (↓) | — | 0,82 | 0,547 | — | geo–geo 0,582 | 0,607 | 0,20–0,31 |
| Diversidad HOG | — | — | — | — | 0,646 (geo 0,583) | geo 0,615 | 0,59 |
| Púrpura en geométricas (real 4–6 %) | — | — | — | — | 32,5 % | 35,3 % | 3,3 % |
| Memorización | — | — | 0/70 SSCD | — | 0 (p95 gris) | 0 | 0 |
| Tiempo por imagen | — | — | 3,07–3,55 s | — | 3,3–3,8 s (API) | — | ~3 s |

\* Sesgada a favor de C, que entrenó con piezas que ahora están en val v3.1.
† Test histórico contaminado: no es una evaluación independiente.

## 3. Resultado principal de cada experimento

- **02–03:** LoRA a 512 px cabe en 8 GB.
- **04:** 7 clases; partición v2 por `grupo_rf`.
- **05–06:** los nombres sikka no condicionan.
- **07:** las descripciones visuales sí condicionan; nace C.
- **08:** los tokens aprendibles no aportan una mejora distinguible.
- **09:** el *augmentation* no es la causa del problema estructural.
- **11:** evaluación histórica; figurativas mucho mejor que geométricas; **el test resultó contaminado**.
- **13–14:** no hay copias (SSCD validado), pero sí fugas entre particiones.
- **15–18:** partición por pieza física v3.1.
- **19:** C_v3, línea base honesta: 58,7 %.
- **20–21:** el texto no corrige la estructura geométrica.
- **22a:** el muestreo por pieza es prometedor sobre el papel (sin entrenar).
- **24:** img2img con plantilla y s = 0,80 resuelve la estructura y el color de las geométricas.
- **Kantu:** integración reproducible; demostración temporal, ya cerrada.

## 4. Mejor modelo

**C_v3** (RUN_ID `20261129_201632`, adaptador `lora/linea_base_c_v3/20261129_201632/mejor/`, paso 600):
- en **modalidad libre** para las figurativas;
- en **modalidad guiada con s = 0,80** para las geométricas.

Motivos:
- es el único entrenado sin fugas conocidas;
- ningún rival lo supera de forma distinguible;
- está integrado y reproducido en la aplicación.

## 5. Limitaciones importantes

1. Validación v3.1 pequeña: 75 fotos y 22 piezas; talin con 1 pieza.
2. Test histórico contaminado (46/100) y ya utilizado.
3. Sin evaluación humana: todas las plantillas están vacías.
4. SSCD solo se aplicó al modelo C, no a C_v3.
5. Las métricas de imagen usan 10 muestras por clase (unos ±15 pt).
6. En modalidad libre, las geométricas tienen estructura genérica y un 32–38 % de púrpura.
7. Las captions de E21 y las revisiones visuales no se verificaron de forma independiente.
8. La resolución declarada del conjunto (224 px) difiere de la leída (244 px).
9. Los motivos son indonesios; Kantu tiene identidad andina.

## 6. Rutas de evidencia

| Evidencia | Ruta |
|---|---|
| Registro de ejecuciones | `<PROYECTO>/REGISTRO_EXPERIMENTOS.md`, `<PROYECTO>/notebooks_ejecutados/registro_experimentos.json` |
| Configuración de C_v3 | `resultados/linea_base_c_v3/20261129_201632/config.json` |
| Resumen de C_v3 | `resultados/linea_base_c_v3/20261129_201632/resumen.json`, `resumen_tecnico.md` |
| Prompts de C_v3 | `lora/linea_base_c_v3/20261129_201632/mejor/prompts.json` |
| Partición v3.1 | `resultados/manifiesto_v3_1/20261129_195108/manifiesto_piloto_v3_1.csv` |
| Protocolo congelado del test | `resultados/evaluacion_final/20261129_143300/protocolo_congelado.json` |
| SSCD | `resultados/auditoria_independencia/20261129_164733/`; `<MODELOS>/sscd/PROCEDENCIA.md` |
| Cierre de E21 | `resultados/exp21_analisis/20261202_213821/CIERRE_EXPERIMENTO_21.md`, `informe_exp21.md`, `resumen.json` |
| Propuesta E22 | `resultados/diagnostico_muestreo_pieza/20261202_221621/PROPUESTA_EXPERIMENTO_22.md` |
| Propuesta E23 | `resultados/propuesta_exp23_y_alternativas/20261202_223500/PROPUESTA.md` |
| img2img | `resultados/img2img_plantillas/20261202_225046/INFORME.md`, `tablas/plantillas.csv` |
| Integración | Repositorio Kantu Textiles, rama `integracion-motiflora-cv3`: `docs/INTEGRACION_MODELO.md`, `backend/probar_modelo.py` |

## 7. Métricas y resultados pendientes

| Pendiente | Estado | Qué hace falta |
|---|---|---|
| Evaluación humana ciega (70 + 140 + 240 + 105 imágenes) | Plantillas preparadas, 0 celdas rellenas | Evaluadores (≥ 3), escalas de 1 a 5, acuerdo entre evaluadores |
| SSCD sobre C_v3 y sobre la guiada | No ejecutado | Volver a ejecutar el protocolo del nb 14 con generadas de C_v3 (el modelo ya está descargado) |
| SSCD de las plantillas frente a train | No ejecutado | Comparar las 8 plantillas con las 804 fotos de train |
| Accuracy, Precision, Recall, F1, Macro-F1 | No calculadas | Clasificador independiente entrenado con train v3.1 |
| FID / KID | No calculadas | Rasgos Inception (requiere descargarlos); con estos datos, mejor KID |
| CLIPScore | No calculado | CLIP de imagen (requiere descargarlo) |
| LPIPS | No calculado | Pesos de LPIPS (requiere descargarlos) |
| E22 | Preparado y aplazado | Autorización para entrenar (unos 35 min) |
| E23 | Propuesta | Autorización (unas 2 h); probabilidad de éxito baja |
| Completar los nb 00 e informe_dataset | Incompletos | Volver a ejecutarlos (sin efecto en los modelos) |
