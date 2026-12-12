# Registro de experimentos · MotifLoRA-Sikka

_Generado automáticamente por `herramientas/registro.py` · 2026-12-12T14:08:49._ Fuente de verdad: `notebooks_ejecutados/registro_experimentos.json`.

`~modelos` = `/home/ronaldo/modelos/generativos`. Los notebooks ejecutados (con salidas) están en `notebooks_ejecutados/`; los notebooks de la raíz del proyecto son las **versiones fuente** (sin salidas).

## Resumen

| exp. | RUN_ID | tipo | estado | notebook ejecutado | métricas principales |
|---|---|---|---|---|---|
| 00 | `20261114_en_proyecto` | exploracion | ⚠️ incompleto | [00_Exploracion_Motif_Sikka_ROI__20261114_en_proyecto__INCOMPLETO.ipynb](notebooks_ejecutados/00_Exploracion_Motif_Sikka_ROI__20261114_en_proyecto__INCOMPLETO.ipynb) | — |
| 00_prueba | `20261129_prueba_apagado` | prueba_sistema | ⚠️ incompleto | [00_Prueba_Sistema_Registro__20261129_prueba_apagado__EN_CURSO.ipynb](notebooks_ejecutados/en_curso/00_Prueba_Sistema_Registro__20261129_prueba_apagado__EN_CURSO.ipynb) | — |
| 00_prueba | `20261129_prueba_fallo` | prueba_sistema | ❌ fallido | [00_Prueba_Sistema_Registro__20261129_prueba_fallo__FALLIDO.ipynb](notebooks_ejecutados/00_Prueba_Sistema_Registro__20261129_prueba_fallo__FALLIDO.ipynb) | — |
| 00_prueba | `20261129_prueba_ok` | prueba_sistema | ✅ completado | [00_Prueba_Sistema_Registro__20261129_prueba_ok.ipynb](notebooks_ejecutados/00_Prueba_Sistema_Registro__20261129_prueba_ok.ipynb) | suma_y: 30 |
| 01 | `20261114_en_proyecto` | preparacion_datos | ✅ completado | [01_Preparacion_Dataset__20261114_en_proyecto.ipynb](notebooks_ejecutados/01_Preparacion_Dataset__20261114_en_proyecto.ipynb) | — |
| 02 | `20261118_100854` | prueba_entrenamiento | ✅ completado | [02_Prueba_Entrenamiento_LoRA__20261118_100854.ipynb](notebooks_ejecutados/02_Prueba_Entrenamiento_LoRA__20261118_100854.ipynb) | actualizaciones: 20; parametros_LoRA: 1594368 |
| 03 | `20261118_105218` | comparacion | ☑️ completado (sin notebook ejecutado) | — | 256 × 256: completado, 1.606 s/act, VRAM 1.748 GiB; 512 × 512: completado, 1.274 s/act, VRAM 1.933 GiB |
| 04 | `20261118_134028` | seleccion_datos | ☑️ completado (sin notebook ejecutado) | — | clases: 7; train/val/test: 874/95/100 |
| 05 | `20261118_140517_validacion` | validacion | ☑️ completado (sin notebook ejecutado) | — | actualizaciones: 4; val_upstream: 0.16515; val_mejor: 0.16465 |
| 05 | `20261118_140748_validacion` | validacion | ⚠️ incompleto | — | — |
| 05 | `20261118_140930_validacion` | validacion | ✅ completado | [05_Piloto_LoRA_Condicionado__20261118_140930_validacion.ipynb](notebooks_ejecutados/05_Piloto_LoRA_Condicionado__20261118_140930_validacion.ipynb) | actualizaciones: 4; val_upstream: 0.16515; val_mejor: 0.16466 |
| 05 | `20261118_142521_validacion` | validacion | ✅ completado | [05_Piloto_LoRA_Condicionado__20261118_142521_validacion.ipynb](notebooks_ejecutados/05_Piloto_LoRA_Condicionado__20261118_142521_validacion.ipynb) | actualizaciones: 4; val_upstream: 0.16898; val_mejor: 0.16854 |
| 05 | `20261118_145414` | entrenamiento | ✅ completado | [05_Piloto_LoRA_Condicionado__20261118_145414.ipynb](notebooks_ejecutados/05_Piloto_LoRA_Condicionado__20261118_145414.ipynb) | actualizaciones: 300; val_upstream: 0.16898; val_mejor: 0.16569 |
| 06 | `20261118_152223` | diagnostico | ✅ completado | [06_Diagnostico_Condicionamiento__20261118_152223.ipynb](notebooks_ejecutados/06_Diagnostico_Condicionamiento__20261118_152223.ipynb) | sens_upstream_%: 16.8; sens_lora_%: 27.4 |
| 07 | `20261127_143133_validacion` | validacion | ⚠️ incompleto | — | — |
| 07 | `20261127_143217_validacion` | validacion | ✅ completado | [07_LoRA_Prompts_Descriptivos__20261127_143217_validacion.ipynb](notebooks_ejecutados/07_LoRA_Prompts_Descriptivos__20261127_143217_validacion.ipynb) | — |
| 07 | `20261127_144344` | entrenamiento | ✅ completado | [07_LoRA_Prompts_Descriptivos__20261127_144344.ipynb](notebooks_ejecutados/07_LoRA_Prompts_Descriptivos__20261127_144344.ipynb) | actualizaciones: 600; mejor_paso: 600; val_mejor: 0.16522; sens_val_A_upstream_%: 16.8; sens_val_B_nombres_300_%: 27.4; sens_val_C300_descriptivo_%: 62.1; sens_val_C_descriptivo_%: 77.9 |
| 08 | `20261127_182535_validacion` | validacion | ⚠️ incompleto | — | — |
| 08 | `20261127_182601_validacion` | validacion | ⚠️ incompleto | — | — |
| 08 | `20261127_183749_validacion` | validacion | ⚠️ incompleto | — | — |
| 08 | `20261127_184726_validacion` | validacion | ✅ completado | [08_Embeddings_Aprendibles__20261127_184726_validacion.ipynb](notebooks_ejecutados/08_Embeddings_Aprendibles__20261127_184726_validacion.ipynb) | — |
| 08 | `20261127_185636` | entrenamiento | ✅ completado | [08_Embeddings_Aprendibles__20261127_185636.ipynb](notebooks_ejecutados/08_Embeddings_Aprendibles__20261127_185636.ipynb) | actualizaciones: 300; mejor_paso: 250; sens_val_A_upstream_%: 28.4; sens_val_B_nombres_300_%: 37.9; sens_val_C_descriptivo_%: 77.9; sens_val_D0_tokens_ini_%: 70.5; sens_val_D_tokens_%: 80.0 |
| 09 | `20261129_141450` | diagnostico | ✅ completado | [09_Diagnostico_Augmentation__20261129_141450.ipynb](notebooks_ejecutados/09_Diagnostico_Augmentation__20261129_141450.ipynb) | region_central_garantizada: 0.643; estructura_objetivo_menos_controles: -0.005; decision: no ejecutar 10; conservar C |
| 11 | `20261129_143300` | evaluacion | ✅ completado | [11_Evaluacion_Final__20261129_143300.ipynb](notebooks_ejecutados/11_Evaluacion_Final__20261129_143300.ipynb) | sens_test_A_%: 31.0; sens_test_B_%: 43.0; sens_test_C_%: 70.0; sens_test_D_%: 72.0; knn_C_%: 31.4; memorizacion: 0/280 |
| 11b | `20261129_160055` | validacion_visual | ✅ completado | [11b_Validacion_Visual_Modelo_C__20261129_160055.ipynb](notebooks_ejecutados/11b_Validacion_Visual_Modelo_C__20261129_160055.ipynb) | imagenes_revisables: 70; sens_test_C_%: 70.0; knn_hog_C_%: 31.4; clipscore: no disponible (requiere descarga); lpips: no disponible (requiere instalación); evaluacion_humana: pendiente |
| 13 | `20261129_161634` | evaluacion | ❌ fallido | [13_Evaluacion_Novedad_Memorizacion__20261129_161634__FALLIDO.ipynb](notebooks_ejecutados/13_Evaluacion_Novedad_Memorizacion__20261129_161634__FALLIDO.ipynb) | — |
| 13 | `20261129_162032` | evaluacion | ✅ completado | [13_Evaluacion_Novedad_Memorizacion__20261129_162032.ipynb](notebooks_ejecutados/13_Evaluacion_Novedad_Memorizacion__20261129_162032.ipynb) | generadas_analizadas: 70; comparaciones: 489440; detector_principal: ssim; TPR_principal_%: 20.0; marcadas_fiables: 0; marcadas_cualquiera: 0 |
| 13b | `20261129_162833` | evaluacion | ✅ completado | [13b_Deteccion_Copias_Alineacion__20261129_162833.ipynb](notebooks_ejecutados/13b_Deteccion_Copias_Alineacion__20261129_162833.ipynb) | pares_duplicados_train: 8; detector_principal: ncc_alineada_z; TPR_principal_%: 5.8; detectores_fiables: 0; marcadas_fiables: 0; marcadas_cualquiera: 0 |
| 13b | `20261129_163358` | evaluacion | ✅ completado | [13b_Deteccion_Copias_Alineacion__20261129_163358.ipynb](notebooks_ejecutados/13b_Deteccion_Copias_Alineacion__20261129_163358.ipynb) | pares_duplicados_train: 8; detector_principal: ncc_alineada_z; TPR_principal_%: 5.8; detectores_fiables: 0; marcadas_fiables: 0; marcadas_cualquiera: 0; ncc_gen_max: 0.56; ncc_val_mediana: 0.607; AUC_copias_tf_train+vae_vs_gen_ncc: 1.0; %copias_tf_train+vae_sobre_gen_max_ncc: 100.0 |
| 14 | `20261129_164733` | auditoria | ✅ completado | [14_Auditoria_Independencia_SSCD__20261129_164733.ipynb](notebooks_ejecutados/14_Auditoria_Independencia_SSCD__20261129_164733.ipynb) | sscd_gen_max: 0.612; sscd_val_mediana: 0.759; sscd_%copias_tf_train+vae_sobre_gen_max: 100.0; pares_val_train: 93; val_con_candidato: 28; pares_train_train: 473; revision_visual: pendiente (decisiones en archivo aparte) |
| 14b | `20261129_165700` | analisis_sensibilidad | ✅ completado | [14b_Sensibilidad_Validacion_Auditada__20261129_165700.ipynb](notebooks_ejecutados/14b_Sensibilidad_Validacion_Auditada__20261129_165700.ipynb) | val_misma_pieza: 15; val_dudoso: 11; val_indep_estricto_n: 69; sens_C_completo_%: 77.9; sens_C_estricto_%: 75.4; sens_A_estricto_%: 23.2 |
| 15 | `20261129_170342` | auditoria | ✅ completado | [15_Evidencias_Por_Pieza__20261129_170342.ipynb](notebooks_ejecutados/15_Evidencias_Por_Pieza__20261129_170342.ipynb) | pares_E3_revision: 168; componentes_auto: 378; mayor_componente_auto: 12; mayor_componente_con_E3: 38 |
| 15b | `20261129_170901` | datos | ✅ completado | [15b_Manifiesto_v3_Por_Pieza__20261129_170901.ipynb](notebooks_ejecutados/15b_Manifiesto_v3_Por_Pieza__20261129_170901.ipynb) | piezas: 296; bloques: 274; train_v3: 657; val_v3: 129; reservado: 283; test_hist_misma_pieza_train: 46; val_v3_en_train_de_C: 114 |
| 16 | `20261129_172136` | datos | ⚠️ incompleto | [16_Manifiesto_v3_Definitivo__20261129_172136.ipynb](notebooks_ejecutados/16_Manifiesto_v3_Definitivo__20261129_172136.ipynb) | train_img: 730; val_img: 149; train_piezas: 211; val_piezas: 41; reservadas: 185; cuarentena: 5; integridad_ok: True |
| 17 | `20261129_172756` | datos | ✅ completado | [17_Depuracion_Validacion_Revision__20261129_172756.ipynb](notebooks_ejecutados/17_Depuracion_Validacion_Revision__20261129_172756.ipynb) | transferidas: 25; val_limpias_a_revisar: 16; candidatas: 40 |
| 17 | `20261129_172927` | datos | ✅ completado | [17_Depuracion_Validacion_Ronda2__20261129_172927.ipynb](notebooks_ejecutados/17_Depuracion_Validacion_Ronda2__20261129_172927.ipynb) | transferidas: 25; val_limpias_a_revisar: 16; candidatas: 27 |
| 18 | `20261129_173215` | datos | ❌ fallido | [18_Manifiesto_v3_1__20261129_173215__FALLIDO.ipynb](notebooks_ejecutados/18_Manifiesto_v3_1__20261129_173215__FALLIDO.ipynb) | — |
| 18 | `20261129_194241` | datos | ❌ fallido | [18_Manifiesto_v3_1__20261129_194241__FALLIDO.ipynb](notebooks_ejecutados/18_Manifiesto_v3_1__20261129_194241__FALLIDO.ipynb) | — |
| 18 | `20261129_194301` | datos | ❌ fallido | [18_Manifiesto_v3_1__20261129_194301__FALLIDO.ipynb](notebooks_ejecutados/18_Manifiesto_v3_1__20261129_194301__FALLIDO.ipynb) | — |
| 18 | `20261129_194341` | datos | ✅ completado | [18_Manifiesto_v3_1__20261129_194341.ipynb](notebooks_ejecutados/18_Manifiesto_v3_1__20261129_194341.ipynb) | train_img: 779; val_img: 100; val_piezas: 28; transferidas: 26; nuevas_val: 13; talin_val_piezas: 1; revision_usuario: pendiente |
| 18 | `20261129_195108` | datos | ✅ completado | [18_Manifiesto_v3_1__20261129_195108.ipynb](notebooks_ejecutados/18_Manifiesto_v3_1__20261129_195108.ipynb) | train_img: 804; val_img: 75; val_piezas: 22; transferidas: 30; nuevas_val: 11; talin_val_piezas: 1; revision_usuario: pendiente |
| 18b | `20261129_194943` | revision | ✅ completado | [18b_Revision_Resolucion_Original__20261129_194943.ipynb](notebooks_ejecutados/18b_Revision_Resolucion_Original__20261129_194943.ipynb) | piezas_revisadas: 6 |
| 19 | `20261129_195634_validacion` | validacion | ❌ fallido | [19_Linea_Base_C_v3__20261129_195634_validacion__FALLIDO.ipynb](notebooks_ejecutados/19_Linea_Base_C_v3__20261129_195634_validacion__FALLIDO.ipynb) | — |
| 19 | `20261129_195718_validacion` | validacion | ❌ fallido | [19_Linea_Base_C_v3__20261129_195718_validacion__FALLIDO.ipynb](notebooks_ejecutados/19_Linea_Base_C_v3__20261129_195718_validacion__FALLIDO.ipynb) | — |
| 19 | `20261129_200652_validacion` | validacion | ✅ completado | [19_Linea_Base_C_v3__20261129_200652_validacion.ipynb](notebooks_ejecutados/19_Linea_Base_C_v3__20261129_200652_validacion.ipynb) | val_mejor: 0.1689738780260086; paso_mejor: 4 |
| 19 | `20261129_201632` | entrenamiento | ✅ completado | [19_Linea_Base_C_v3__20261129_201632.ipynb](notebooks_ejecutados/19_Linea_Base_C_v3__20261129_201632.ipynb) | val_eps_mejor: 0.16507; paso_mejor: 600; sens_val_%: 58.7; knn_hog_%: 34.3; diversidad_hog: 0.646 |
| 20 | `20261202_115043_validacion` | diagnostico | ❌ fallido | [20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115043_validacion__FALLIDO.ipynb](notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115043_validacion__FALLIDO.ipynb) | — |
| 20 | `20261202_115058_validacion` | diagnostico | ❌ fallido | [20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115058_validacion__FALLIDO.ipynb](notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115058_validacion__FALLIDO.ipynb) | knn_hog_geo_%: {'A': 50.0, 'B': 50.0, 'C': 50.0, 'C_v3_nb19': 50.0}; knn_hog_fig_%: {'A': 0.0, 'B': 0.0, 'C': 0.0, 'C_v3_nb19': 0.0}; corr_geo_geo: {'A': 0.519, 'B': 0.586, 'C': 0.608, 'C_v3_nb19': 0.515}; purpura_geo_%: {'A': 50.18, 'B': 45.5, 'C': 42.41, 'C_v3_nb19': 50.18}; purpura_geo_real_train_%: 2.85; diversidad_hog_geo: {'A': 0.46, 'B': 0.68, 'C': 0.58, 'C_v3_nb19': 0.46}; s_por_imagen: 3.44; repro_A_vs_nb19_dif_media: 2.57; criterio_auto_B: False; criterio_auto_C: False; imagenes: 18; evaluacion_humana: pendiente (plantillas vacías) |
| 20 | `20261202_115339_validacion` | diagnostico | ✅ completado | [20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115339_validacion.ipynb](notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115339_validacion.ipynb) | knn_hog_geo_%: {'A': 50.0, 'B': 50.0, 'C': 50.0, 'C_v3_nb19': 50.0}; knn_hog_fig_%: {'A': 0.0, 'B': 0.0, 'C': 0.0, 'C_v3_nb19': 0.0}; corr_geo_geo: {'A': 0.519, 'B': 0.586, 'C': 0.608, 'C_v3_nb19': 0.515}; purpura_geo_%: {'A': 50.18, 'B': 45.5, 'C': 42.41, 'C_v3_nb19': 50.18}; purpura_geo_real_train_%: 2.85; diversidad_hog_geo: {'A': 0.46, 'B': 0.68, 'C': 0.58, 'C_v3_nb19': 0.46}; s_por_imagen: 3.42; repro_A_vs_nb19_dif_media: 2.57; criterio_auto_B: False; criterio_auto_C: False; imagenes: 18; evaluacion_humana: pendiente (plantillas vacías) |
| 20 | `20261202_115539` | diagnostico | ✅ completado | [20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115539.ipynb](notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115539.ipynb) | knn_hog_geo_%: {'A': 25.0, 'B': 30.0, 'C': 25.0, 'C_v3_nb19': 25.0}; knn_hog_fig_%: {'A': 40.0, 'B': 26.67, 'C': 33.33, 'C_v3_nb19': 40.0}; corr_geo_geo: {'A': 0.591, 'B': 0.567, 'C': 0.638, 'C_v3_nb19': 0.591}; purpura_geo_%: {'A': 33.43, 'B': 34.82, 'C': 28.8, 'C_v3_nb19': 33.47}; purpura_geo_real_train_%: 6.06; diversidad_hog_geo: {'A': 0.57, 'B': 0.64, 'C': 0.6, 'C_v3_nb19': 0.57}; s_por_imagen: 3.56; repro_A_vs_nb19_dif_media: 1.8; criterio_auto_B: False; criterio_auto_C: False; imagenes: 105; evaluacion_humana: pendiente (plantillas vacías) |
| 21 | `20261202_193504_validacion` | validacion | ❌ fallido | [21_Entrenamiento_Captions_Estructurales__20261202_193504_validacion__FALLIDO.ipynb](notebooks_ejecutados/21_Entrenamiento_Captions_Estructurales__20261202_193504_validacion__FALLIDO.ipynb) | — |
| 21 | `20261202_194615_validacion` | validacion | ✅ completado | [21_Entrenamiento_Captions_Estructurales__20261202_194615_validacion.ipynb](notebooks_ejecutados/21_Entrenamiento_Captions_Estructurales__20261202_194615_validacion.ipynb) | val_mejor_P_A: 0.16896933317184448; paso_mejor: 4; paso_final: 4; knn_geo_P_A_C_v3: 25.0; knn_geo_P_A_E21: 50.0; knn_geo_P_E21_C_v3: 50.0; knn_geo_P_E21_E21: 25.0; corr_geo_P_A_C_v3: 0.571; corr_geo_P_A_E21: 0.431; corr_geo_P_E21_C_v3: 0.638; corr_geo_P_E21_E21: 0.401; evaluacion_humana: pendiente |
| 21 | `20261202_195715` | entrenamiento | ✅ completado | [21_Entrenamiento_Captions_Estructurales__20261202_195715.ipynb](notebooks_ejecutados/21_Entrenamiento_Captions_Estructurales__20261202_195715.ipynb) | val_mejor_P_A: 0.16510872542858124; paso_mejor: 600; paso_final: 600; knn_geo_P_A_C_v3: 25.0; knn_geo_P_A_E21: 27.5; knn_geo_P_E21_C_v3: 35.0; knn_geo_P_E21_E21: 22.5; corr_geo_P_A_C_v3: 0.582; corr_geo_P_A_E21: 0.607; corr_geo_P_E21_C_v3: 0.58; corr_geo_P_E21_E21: 0.581; evaluacion_humana: pendiente |
| 21a | `20261202_120843` | diagnostico | ⚠️ incompleto | [21a_Auditoria_Estructural_Train__20261202_120843__EN_CURSO.ipynb](notebooks_ejecutados/en_curso/21a_Auditoria_Estructural_Train__20261202_120843__EN_CURSO.ipynb) | — |
| 21a | `20261202_120850_validacion` | diagnostico | ✅ completado | [21a_Auditoria_Estructural_Train__20261202_120850_validacion.ipynb](notebooks_ejecutados/21a_Auditoria_Estructural_Train__20261202_120850_validacion.ipynb) | geo_piezas: 4; geo_imagenes: 29; piezas_desproporcionadas: 4; talin_top1_%: 100.0; purpura_real_train_%: 6.95; hojas_contacto: 4 |
| 21a | `20261202_120906` | diagnostico | ✅ completado | [21a_Auditoria_Estructural_Train__20261202_120906.ipynb](notebooks_ejecutados/21a_Auditoria_Estructural_Train__20261202_120906.ipynb) | geo_piezas: 129; geo_imagenes: 456; piezas_desproporcionadas: 14; talin_top1_%: 20.2; purpura_real_train_%: 4.37; hojas_contacto: 17 |
| 21b | `20261202_121750_validacion` | preparacion_datos | ✅ completado | [21b_Captions_Estructurales__20261202_121750_validacion.ipynb](notebooks_ejecutados/21b_Captions_Estructurales__20261202_121750_validacion.ipynb) | imagenes_captionadas: 38; geo_imagenes: 29; geo_piezas: 4; excepciones_por_imagen: 0; captions_distintos: 7; tokens_max: 51; conf_baja_imagenes: 0; fotos_a_revisar: 3; verificado_humano: no; listo_para_entrenar: pendiente de revisión humana y autorización |
| 21b | `20261202_121812` | preparacion_datos | ❌ fallido | [21b_Captions_Estructurales__20261202_121812__FALLIDO.ipynb](notebooks_ejecutados/21b_Captions_Estructurales__20261202_121812__FALLIDO.ipynb) | — |
| 21b | `20261202_121830` | preparacion_datos | ✅ completado | [21b_Captions_Estructurales__20261202_121830.ipynb](notebooks_ejecutados/21b_Captions_Estructurales__20261202_121830.ipynb) | imagenes_captionadas: 804; geo_imagenes: 456; geo_piezas: 129; excepciones_por_imagen: 28; captions_distintos: 71; tokens_max: 57; conf_baja_imagenes: 29; fotos_a_revisar: 39; verificado_humano: no; listo_para_entrenar: pendiente de revisión humana y autorización |
| 21c | `20261202_122223_validacion` | preparacion_datos | ✅ completado | [21c_Revision_Dirigida_Captions__20261202_122223_validacion.ipynb](notebooks_ejecutados/21c_Revision_Dirigida_Captions__20261202_122223_validacion.ipynb) | baja_confianza: 0; marcadas: 2; hojas: 3; solapadas_A_y_B: 0 |
| 21c | `20261202_122231` | preparacion_datos | ✅ completado | [21c_Revision_Dirigida_Captions__20261202_122231.ipynb](notebooks_ejecutados/21c_Revision_Dirigida_Captions__20261202_122231.ipynb) | baja_confianza: 29; marcadas: 39; hojas: 25; solapadas_A_y_B: 2 |
| 21d | `20261202_123138_validacion` | preparacion_datos | ✅ completado | [21d_Captions_v2_Revision_y_Protocolo__20261202_123138_validacion.ipynb](notebooks_ejecutados/21d_Captions_v2_Revision_y_Protocolo__20261202_123138_validacion.ipynb) | imagenes: 40; captions_distintos: 11; imagenes_con_caption_cambiado_vs_v1: 29; filas_anotacion_cambiadas: 22; excepciones_por_imagen: 2; ambiguas: 5; no_identificables: 2; a_revisar_por_usuario: 11; tokens_max: 59; talin_piezas_respaldan: 1/1; verificado_humano: no; listo_para_entrenar: pendiente de autorización |
| 21d | `20261202_123156` | preparacion_datos | ✅ completado | [21d_Captions_v2_Revision_y_Protocolo__20261202_123156.ipynb](notebooks_ejecutados/21d_Captions_v2_Revision_y_Protocolo__20261202_123156.ipynb) | imagenes: 804; captions_distintos: 79; imagenes_con_caption_cambiado_vs_v1: 162; filas_anotacion_cambiadas: 22; excepciones_por_imagen: 38; ambiguas: 18; no_identificables: 4; a_revisar_por_usuario: 105; tokens_max: 59; talin_piezas_respaldan: 23/24; verificado_humano: no; listo_para_entrenar: pendiente de autorización |
| 21e | `20261202_181407` | preparacion_datos | ✅ completado | [21e_Captions_v3_Provisionales__20261202_181407.ipynb](notebooks_ejecutados/21e_Captions_v3_Provisionales__20261202_181407.ipynb) | imagenes: 804; captions_distintos: 78; imagenes_cambiadas_vs_v2: 57; propuestas_aplicadas: 105/105; conflictos: 0; pendientes_confirmacion: 18; extension_por_pieza: 9; tokens_max: 59; defectos_fotograficos: 0; verificado_humano: no; listo_para_entrenar: pendiente de confirmación y autorización |
| 21f | `20261202_191541` | preparacion_datos | ✅ completado | [21f_Captions_v4_Criterios_K1_K5__20261202_191541.ipynb](notebooks_ejecutados/21f_Captions_v4_Criterios_K1_K5__20261202_191541.ipynb) | imagenes: 804; captions_distintos: 80; imagenes_cambiadas_vs_v3: 61; imagenes_cambiadas_vs_v2: 109; decisiones_18_iguales_a_ia: 14; conflictos: 0; tokens_max: 59; verificado_humano: no; listo_para_entrenar: pendiente de confirmación y autorización |
| 21g | `20261202_193432` | preparacion_datos | ✅ completado | [21g_Captions_v5_Verificacion_Final__20261202_193432.ipynb](notebooks_ejecutados/21g_Captions_v5_Verificacion_Final__20261202_193432.ipynb) | imagenes: 804; captions_distintos: 80; imagenes_cambiadas_vs_v4: 24; tokens_max: 59; encuadre: 0; defectos_fotograficos: 0; colores: 0; verificado_humano: no; listo_para_entrenar: sí (autorizado; falta la comprobación de hiperparámetros en seco) |
| 21h | `20261202_213821` | evaluacion | ✅ completado | [21h_Analisis_Exp21_vs_Cv3__20261202_213821.ipynb](notebooks_ejecutados/21h_Analisis_Exp21_vs_Cv3__20261202_213821.ipynb) | knn_hog_geo_P_A_C_v3: 25.0; knn_hog_geo_P_A_E21: 27.5; knn_hog_fig_P_A_C_v3: 46.7; knn_hog_fig_P_A_E21: 53.3; corr_geo_geo_P_A_C_v3: 0.582; corr_geo_geo_P_A_E21: 0.607; diversidad_hog_geo_C_v3: 0.583; diversidad_hog_geo_E21: 0.615; purpura_geo_C_v3_%: 32.5; purpura_geo_E21_%: 35.3; purpura_geo_real_%: 6.1; val_paso_600_C_v3: 0.16507; val_paso_600_E21: 0.16511; paso_mejor_E21: 600; memorizacion_sobre_umbral: 0; evaluacion_humana: pendiente (plantillas vacías) |
| 21i | `20261202_222327` | evaluacion | ✅ completado | [21i_Evaluacion_Ciega_Exp21__20261202_222327.ipynb](notebooks_ejecutados/21i_Evaluacion_Ciega_Exp21__20261202_222327.ipynb) | imagenes_a_evaluar: 140; por_clase_y_modelo: 10; clave_mostrada: False; material_anterior: sustituido (ids duplicados) |
| 22 | `20261208_204216_validacion` | validacion | ✅ completado | [22_Muestreo_Equilibrado_Por_Pieza__20261208_204216_validacion.ipynb](notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_204216_validacion.ipynb) | val_mejor: 0.16902987658977509; paso_mejor: 4; calendario: E22_a05; equivalencia_cumple: True |
| 22 | `20261208_205159_equivalencia_cv3` | validacion | ✅ completado | [22_Muestreo_Equilibrado_Por_Pieza__20261208_205159_equivalencia_cv3.ipynb](notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_205159_equivalencia_cv3.ipynb) | modo: equivalencia_cv3; calendario: C_v3; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: True; perdidas_vs_C_v3_cumple: True |
| 22 | `20261208_205159_equivalencia_e22` | validacion | ⚠️ incompleto | [22_Muestreo_Equilibrado_Por_Pieza__20261208_205159_equivalencia_e22.ipynb](notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_205159_equivalencia_e22.ipynb) | modo: equivalencia_e22; calendario: E22_a05; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: False; rng_vs_equivalencia_cv3_cumple: False |
| 22 | `20261208_211045_equivalencia_e22` | validacion | ⚠️ incompleto | [22_Muestreo_Equilibrado_Por_Pieza__20261208_211045_equivalencia_e22.ipynb](notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_211045_equivalencia_e22.ipynb) | modo: equivalencia_e22; calendario: E22_a05; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: False; rng_vs_equivalencia_cv3_cumple: False |
| 22 | `20261208_212034_equivalencia_e22` | validacion | ✅ completado | [22_Muestreo_Equilibrado_Por_Pieza__20261208_212034_equivalencia_e22.ipynb](notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_212034_equivalencia_e22.ipynb) | modo: equivalencia_e22; calendario: E22_a05; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: True; rng_vs_equivalencia_cv3_cumple: True |
| 22 | `20261208_212933` | entrenamiento | ✅ completado | [22_Muestreo_Equilibrado_Por_Pieza__20261208_212933.ipynb](notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_212933.ipynb) | val_mejor: 0.1651344746351242; paso_mejor: 600; calendario: E22_a05; equivalencia_cumple: True |
| 22a | `20261202_221621` | diagnostico | ✅ completado | [22a_Diagnostico_Muestreo_Por_Pieza__20261202_221621.ipynb](notebooks_ejecutados/22a_Diagnostico_Muestreo_Por_Pieza__20261202_221621.ipynb) | C_v3: {'piezas_efectivas_total': 153.8, 'fotos_vistas_%': 100.0, 'max_exposicion_foto': 3, 'acepta': None}; E22_a1: {'piezas_efectivas_total': 154.9, 'fotos_vistas_%': 100.0, 'max_exposicion_foto': 3, 'acepta': False}; E22_a05: {'piezas_efectivas_total': 200.5, 'fotos_vistas_%': 100.0, 'max_exposicion_foto': 8, 'acepta': True}; E22_a0: {'piezas_efectivas_total': 218.5, 'fotos_vistas_%': 98.8, 'max_exposicion_foto': 17, 'acepta': False} |
| 22h | `20261208_225116` | analisis | ✅ completado | [22h_Analisis_E22_vs_Cv3__20261208_225116.ipynb](notebooks_ejecutados/22h_Analisis_E22_vs_Cv3__20261208_225116.ipynb) | val_paso_600_C_v3: 0.16507; val_paso_600_E22: 0.16513; val_dif_rel_%: 0.036; knn_hog_objetivo_C_v3: 25.0; knn_hog_objetivo_E22: 35.0; knn_hog_control_C_v3: 38.0; knn_hog_control_E22: 30.0; corr_geo_geo_C_v3: 0.582; corr_geo_geo_E22: 0.527; diversidad_hog_geo_C_v3: 0.583; diversidad_hog_geo_E22: 0.624; acierto_por_imagen_C_v3: 58.7; acierto_por_imagen_E22: 60.0; sscd_mediana_C_v3: 0.504; sscd_mediana_E22: 0.47; criterios_cumplidos: {'K1 ε-MSE val (orientativo)': True, 'K2 kNN-HOG talin+turan_rua': True, 'K3 % acierto por imagen': True, 'K4 diversidad HOG geo y cuota de pieza dominante': False, 'K5 SSCD (originalidad)': True, 'K6 kNN-HOG clases de control': True}; reproducibilidad_generacion_identicas_%: 100.0; evaluacion_humana: pendiente (plantillas vacías) |
| 23 | `20261209_142000_validacion` | validacion | ✅ completado | [23_Duracion_1200_Actualizaciones__20261209_142000_validacion.ipynb](notebooks_ejecutados/23_Duracion_1200_Actualizaciones__20261209_142000_validacion.ipynb) | val_mejor: 0.168973907828331; paso_mejor: 4; val_paso_600: 0.16923; val_final: 0.16897 |
| 23 | `20261209_150000_validacion` | validacion | ✅ completado | [23_Duracion_1200_Actualizaciones__20261209_150000_validacion.ipynb](notebooks_ejecutados/23_Duracion_1200_Actualizaciones__20261209_150000_validacion.ipynb) | val_mejor: 0.16897380352020264; paso_mejor: 4; val_paso_600: 0.16923; val_final: 0.16897 |
| 23 | `20261209_155938` | entrenamiento | ✅ completado | [23_Duracion_1200_Actualizaciones__20261209_155938.ipynb](notebooks_ejecutados/23_Duracion_1200_Actualizaciones__20261209_155938.ipynb) | val_mejor: 0.1644791215658188; paso_mejor: 1200; val_paso_600: 0.16507; val_final: 0.16448 |
| 23h | `20261209_150000_prueba` | validacion | ✅ completado | [23h_Analisis_E23_vs_Cv3__20261209_150000_prueba.ipynb](notebooks_ejecutados/23h_Analisis_E23_vs_Cv3__20261209_150000_prueba.ipynb) | val_C_v3: 0.16507; val_E23_600: 0.16923; val_E23_1200: 0.16897; val_dif_rel_%_principal: 2.362; val_dif_rel_%_ruido: 2.519; knn_hog_geo_C_v3: 25.0; knn_hog_geo_E23_600: 50.0; knn_hog_geo_E23_1200: 50.0; knn_hog_fig_C_v3: 33.3; knn_hog_fig_E23_600: 0.0; knn_hog_fig_E23_1200: 33.3; geometricas_sobre_banda: []; corr_geo_geo_C_v3: 0.518; corr_geo_geo_E23_600: 0.397; corr_geo_geo_E23_1200: 0.403; purpura_%_C_v3: 33.0; purpura_%_E23_600: 3.7; purpura_%_E23_1200: 3.1; acierto_sens_C_v3: 58.7; acierto_sens_E23_600: 50.0; acierto_sens_E23_1200: 50.0; sscd_mediana_C_v3: 0.454; sscd_mediana_E23_600: 0.227; sscd_mediana_E23_1200: 0.21; memorizacion_E23_1200_sobre_umbral: 0; sscd_E23_1200_sobre_tau: 0; reproducibilidad_generacion_identicas_%: 0.0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/) |
| 23h | `20261209_211542` | analisis | ✅ completado | [23h_Analisis_E23_vs_Cv3__20261209_211542.ipynb](notebooks_ejecutados/23h_Analisis_E23_vs_Cv3__20261209_211542.ipynb) | val_C_v3: 0.16507; val_E23_600: 0.16507; val_E23_1200: 0.16448; val_dif_rel_%_principal: -0.361; val_dif_rel_%_ruido: -0.0; knn_hog_geo_C_v3: 25.0; knn_hog_geo_E23_600: 22.5; knn_hog_geo_E23_1200: 42.5; knn_hog_fig_C_v3: 46.7; knn_hog_fig_E23_600: 46.7; knn_hog_fig_E23_1200: 63.3; geometricas_sobre_banda: ['medeng_talin', 'medeng_turan_rua']; corr_geo_geo_C_v3: 0.582; corr_geo_geo_E23_600: 0.581; corr_geo_geo_E23_1200: 0.496; purpura_%_C_v3: 29.3; purpura_%_E23_600: 29.2; purpura_%_E23_1200: 20.9; acierto_sens_C_v3: 58.7; acierto_sens_E23_600: 58.7; acierto_sens_E23_1200: 69.3; sscd_mediana_C_v3: 0.504; sscd_mediana_E23_600: 0.504; sscd_mediana_E23_1200: 0.565; memorizacion_E23_1200_sobre_umbral: 0; sscd_E23_1200_sobre_tau: 0; reproducibilidad_generacion_identicas_%: 100.0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/) |
| 24 | `20261202_225046` | diagnostico | ✅ completado | [24_Factibilidad_Img2Img_Plantillas_Cv3__20261202_225046.ipynb](notebooks_ejecutados/24_Factibilidad_Img2Img_Plantillas_Cv3__20261202_225046.ipynb) | C_v3_st25: {'corr_gris_plantilla': 0.993, 'casi_copias': 24, 'purpura_pct': 0.0, 'diversidad': 0.01, 'knn_acierto_pct': 37.5}; C_v3_st45: {'corr_gris_plantilla': 0.977, 'casi_copias': 24, 'purpura_pct': 0.0, 'diversidad': 0.037, 'knn_acierto_pct': 33.3}; C_v3_st65: {'corr_gris_plantilla': 0.886, 'casi_copias': 8, 'purpura_pct': 0.2, 'diversidad': 0.191, 'knn_acierto_pct': 41.7}; C_v3_st80: {'corr_gris_plantilla': 0.587, 'casi_copias': 0, 'purpura_pct': 3.3, 'diversidad': 0.593, 'knn_acierto_pct': 41.7}; C_v3_st90: {'corr_gris_plantilla': 0.318, 'casi_copias': 0, 'purpura_pct': 7.5, 'diversidad': 0.859, 'knn_acierto_pct': 41.7}; libre_C_v3: {'purpura_pct': 38.398, 'chi2_vs_train': 0.642, 'knn_acierto_pct': 25.0, 'diversidad_semillas': 0.987, 'imagenes': 12.0}; purpura_real_geo_pct: 6.1; evaluacion_humana: pendiente (plantilla vacía) |
| 25a | `20261208_200556` | auditoria | ✅ completado | [25a_Auditoria_Transformaciones_Roboflow__20261208_200556.ipynb](notebooks_ejecutados/25a_Auditoria_Transformaciones_Roboflow__20261208_200556.ipynb) | pares_train: 723; pares_val: 62; estados_train: {'no_concluyente': 391, 'confirmada': 181, 'ambigua': 151}; estados_val: {'no_concluyente': 33, 'ambigua': 17, 'confirmada': 12}; train_confirmados_90_o_transpos: 0; train_confirmados_vertical_o_180: 4; train_confirmados_volteo_h: 7; train_confirmados_identidad: 170; val_confirmados_no_identidad: 1; tau: 0.576635557413101; tau_reg: 0.576; delta: 0.02; precision_semirreal_COMP: 1.0; fpr_negativos_COMP_%: 0.48; metodo_fiable: True; cota_inf_exposiciones_%_max_geometrica_explicita: 0.0; piezas_contradiccion_explicita: 0; archivos_candidatos_revision: 0; recomienda_revision_dataset: False |
| 26 | `20261212_092428_validacion` | validacion | ✅ completado | [26_LoRA_SDXL_Base__20261212_092428_validacion.ipynb](notebooks_ejecutados/26_LoRA_SDXL_Base__20261212_092428_validacion.ipynb) | val_mejor: 0.1590309888124466; paso_mejor: 4; modelo_base: stabilityai/stable-diffusion-xl-base-1.0; resolucion: 768; knn_hog_medio_E26: 14.285714285714286; knn_hog_medio_C_v3: None |
| 26 | `20261212_100726` | entrenamiento | ✅ completado | [26_LoRA_SDXL_Base__20261212_100726.ipynb](notebooks_ejecutados/26_LoRA_SDXL_Base__20261212_100726.ipynb) | val_mejor: 0.15618933737277985; paso_mejor: 600; modelo_base: stabilityai/stable-diffusion-xl-base-1.0; resolucion: 768; knn_hog_medio_E26: 30.0; knn_hog_medio_C_v3: 37.142857142857146 |
| 26h | `20261212_100652_prueba` | analisis | ✅ completado | [26h_Analisis_SDXL_vs_Cv3__20261212_100652_prueba.ipynb](notebooks_ejecutados/26h_Analisis_SDXL_vs_Cv3__20261212_100652_prueba.ipynb) | val_reduccion_vs_base_%_C_v3: 2.59; val_reduccion_vs_base_%_E26: 0.36; knn_hog_geo_A_DPO: 50.0; knn_hog_geo_C_v3: 25.0; knn_hog_geo_A_SDXL: 25.0; knn_hog_geo_E26: 25.0; knn_hog_fig_A_DPO: 0.0; knn_hog_fig_C_v3: 33.3; knn_hog_fig_A_SDXL: 33.3; knn_hog_fig_E26: 0.0; geometricas_sobre_banda: []; geometricas_bajo_banda: []; corr_geo_geo_A_DPO: 0.331; corr_geo_geo_C_v3: 0.518; corr_geo_geo_A_SDXL: 0.373; corr_geo_geo_E26: 0.304; purpura_%_A_DPO: 5.4; purpura_%_C_v3: 33.0; purpura_%_A_SDXL: 2.0; purpura_%_E26: 2.1; purpura_%_real_train: 4.4; acierto_sens_A_DPO: 34.7; acierto_sens_C_v3: 58.7; acierto_sens_A_SDXL: 35.7; acierto_sens_E26: 50.0; sscd_mediana_A_DPO: 0.266; sscd_mediana_C_v3: 0.454; sscd_mediana_A_SDXL: 0.28; sscd_mediana_E26: 0.276; memorizacion_E26_sobre_umbral: 0; sscd_E26_sobre_tau: 0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/) |
| 26h | `20261212_140712` | analisis | ✅ completado | [26h_Analisis_SDXL_vs_Cv3__20261212_140712.ipynb](notebooks_ejecutados/26h_Analisis_SDXL_vs_Cv3__20261212_140712.ipynb) | val_reduccion_vs_base_%_C_v3: 2.59; val_reduccion_vs_base_%_E26: 2.14; knn_hog_geo_A_DPO: 22.5; knn_hog_geo_C_v3: 25.0; knn_hog_geo_A_SDXL: 27.5; knn_hog_geo_E26: 27.5; knn_hog_fig_A_DPO: 23.3; knn_hog_fig_C_v3: 46.7; knn_hog_fig_A_SDXL: 23.3; knn_hog_fig_E26: 36.7; geometricas_sobre_banda: ['sese_weor']; geometricas_bajo_banda: ['medeng_laa_waler', 'medeng_talin']; corr_geo_geo_A_DPO: 0.379; corr_geo_geo_C_v3: 0.582; corr_geo_geo_A_SDXL: 0.303; corr_geo_geo_E26: 0.428; purpura_%_A_DPO: 17.7; purpura_%_C_v3: 29.3; purpura_%_A_SDXL: 3.8; purpura_%_E26: 72.8; purpura_%_real_train: 4.4; acierto_sens_A_DPO: 34.7; acierto_sens_C_v3: 58.7; acierto_sens_A_SDXL: 26.7; acierto_sens_E26: 80.0; sscd_mediana_A_DPO: 0.271; sscd_mediana_C_v3: 0.504; sscd_mediana_A_SDXL: 0.246; sscd_mediana_E26: 0.472; memorizacion_E26_sobre_umbral: 0; sscd_E26_sobre_tau: 0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/) |
| app_demo | `20261129` | aplicacion | ☑️ completado (sin notebook ejecutado) | — | s_por_imagen: 3.5; autocomprobacion: OK |
| informe_dataset | `20261114_en_proyecto` | visualizacion | ⚠️ incompleto | [Visualizaciones_Informe_Motif_Sikka_ROI__20261114_en_proyecto__INCOMPLETO.ipynb](notebooks_ejecutados/Visualizaciones_Informe_Motif_Sikka_ROI__20261114_en_proyecto__INCOMPLETO.ipynb) | — |

## Detalle

### 00 · `20261114_en_proyecto` — ⚠️ incompleto

- **Notebook fuente:** `00_Exploracion_Motif_Sikka_ROI.ipynb`
- **Notebook ejecutado (original):** `00_Exploracion_Motif_Sikka_ROI.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/00_Exploracion_Motif_Sikka_ROI__20261114_en_proyecto__INCOMPLETO.ipynb`
- **Resultados:** `resultados_exploracion_sikka`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 2/9 celdas ejecutadas, 3 con salida, 2 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Ejecutado dentro del notebook del proyecto (sin RUN_ID). Contiene 2 salidas de error y celdas sin ejecutar.

### 00_prueba · `20261129_prueba_apagado` — ⚠️ incompleto

- **Notebook fuente:** `herramientas/prueba_sistema_registro.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `notebooks_ejecutados/en_curso/00_Prueba_Sistema_Registro__20261129_prueba_apagado__EN_CURSO.ipynb`
- **Resultados:** `~modelos/resultados/prueba_sistema_registro/20261129_prueba_apagado`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/5 celdas ejecutadas, 3 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Notas:** apagado simulado · INTERRUMPIDA (proceso inexistente); notebook parcial conservado

### 00_prueba · `20261129_prueba_fallo` — ❌ fallido

- **Notebook fuente:** `herramientas/prueba_sistema_registro.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/prueba_sistema_registro/20261129_prueba_fallo/prueba_sistema_registro__20261129_prueba_fallo__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/00_Prueba_Sistema_Registro__20261129_prueba_fallo__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/prueba_sistema_registro/20261129_prueba_fallo`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 4/5 celdas ejecutadas, 4 con salida, 1 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Notas:** fallo provocado · ERROR: [31mRuntimeError[39m: Fallo deliberado para comprobar el registro de ejecuciones fallidas

### 00_prueba · `20261129_prueba_ok` — ✅ completado

- **Notebook fuente:** `herramientas/prueba_sistema_registro.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/prueba_sistema_registro/20261129_prueba_ok/prueba_sistema_registro_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/00_Prueba_Sistema_Registro__20261129_prueba_ok.ipynb`
- **Resultados:** `~modelos/resultados/prueba_sistema_registro/20261129_prueba_ok`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 5/5 celdas ejecutadas, 5 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** suma_y: 30
- **Notas:** prueba de éxito

### 01 · `20261114_en_proyecto` — ✅ completado

- **Notebook fuente:** `01_Preparacion_Dataset.ipynb`
- **Notebook ejecutado (original):** `01_Preparacion_Dataset.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/01_Preparacion_Dataset__20261114_en_proyecto.ipynb`
- **Resultados:** `resultados_preparacion_sikka`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 13/13 celdas ejecutadas, 13 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Ejecutado dentro del notebook del proyecto (sin RUN_ID).

### 02 · `20261118_100854` — ✅ completado

- **Notebook fuente:** `02_Prueba_Entrenamiento_LoRA.ipynb`
- **Notebook ejecutado (original):** `02_Prueba_Entrenamiento_LoRA.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/02_Prueba_Entrenamiento_LoRA__20261118_100854.ipynb`
- **Resultados:** `~modelos/resultados/smoke_test/20261118_100854`
- **Checkpoints / adaptadores:** `~modelos/lora/smoke_test/20261118_100854`
- **Verificación de salidas:** 13/13 celdas ejecutadas, 13 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** actualizaciones: 20; parametros_LoRA: 1594368
- **Notas:** Smoke test. Ejecutado dentro del notebook del proyecto; RUN_ID tomado de la carpeta de resultados.

### 03 · `20261118_105218` — ☑️ completado (sin notebook ejecutado)

- **Notebook fuente:** `03_Comparacion_Resoluciones_LoRA.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/comparacion_resoluciones/20261118_105218`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** —
- **Métricas principales:** 256 × 256: completado, 1.606 s/act, VRAM 1.748 GiB; 512 × 512: completado, 1.274 s/act, VRAM 1.933 GiB
- **Notas:** El notebook del proyecto no conserva salidas; resultados completos en la carpeta (comparacion_final.json).

### 04 · `20261118_134028` — ☑️ completado (sin notebook ejecutado)

- **Notebook fuente:** `04_Seleccion_Clases_y_Augmentation.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `resultados_seleccion_augmentation/20261118_134028`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** —
- **Métricas principales:** clases: 7; train/val/test: 874/95/100
- **Notas:** Versión definitiva (manifiesto v2). Iteraciones previas: 20261118_112404, 20261118_121030. El notebook del proyecto no conserva salidas.

### 05 · `20261118_140517_validacion` — ☑️ completado (sin notebook ejecutado)

- **Notebook fuente:** `05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/piloto_lora_condicionado/20261118_140517_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_lora_condicionado/20261118_140517_validacion`
- **Verificación de salidas:** —
- **Métricas principales:** actualizaciones: 4; val_upstream: 0.16515; val_mejor: 0.16465
- **Notas:** Prueba de integración.

### 05 · `20261118_140748_validacion` — ⚠️ incompleto

- **Notebook fuente:** `05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/piloto_lora_condicionado/20261118_140748_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_lora_condicionado/20261118_140748_validacion`
- **Verificación de salidas:** —
- **Notas:** Entrenamiento de prueba terminado (resultado_entrenamiento.json) pero sin resumen.json ni notebook ejecutado: ejecución interrumpida después del bucle.

### 05 · `20261118_140930_validacion` — ✅ completado

- **Notebook fuente:** `05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/piloto_lora_condicionado/20261118_140930_validacion/05_validacion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/05_Piloto_LoRA_Condicionado__20261118_140930_validacion.ipynb`
- **Resultados:** `~modelos/resultados/piloto_lora_condicionado/20261118_140930_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_lora_condicionado/20261118_140930_validacion`
- **Verificación de salidas:** 17/17 celdas ejecutadas, 17 con salida, 0 errores, 2 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** actualizaciones: 4; val_upstream: 0.16515; val_mejor: 0.16466
- **Notas:** Prueba de integración.

### 05 · `20261118_142521_validacion` — ✅ completado

- **Notebook fuente:** `05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/piloto_lora_condicionado/20261118_142521_validacion/05_integracion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/05_Piloto_LoRA_Condicionado__20261118_142521_validacion.ipynb`
- **Resultados:** `~modelos/resultados/piloto_lora_condicionado/20261118_142521_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_lora_condicionado/20261118_142521_validacion`
- **Verificación de salidas:** 17/17 celdas ejecutadas, 17 con salida, 0 errores, 2 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** actualizaciones: 4; val_upstream: 0.16898; val_mejor: 0.16854
- **Notas:** Prueba de integración.

### 05 · `20261118_145414` — ✅ completado

- **Notebook fuente:** `05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/piloto_lora_condicionado/20261118_145414/05_piloto_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/05_Piloto_LoRA_Condicionado__20261118_145414.ipynb`
- **Resultados:** `~modelos/resultados/piloto_lora_condicionado/20261118_145414`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_lora_condicionado/20261118_145414`
- **Verificación de salidas:** 17/17 celdas ejecutadas, 17 con salida, 0 errores, 2 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** actualizaciones: 300; val_upstream: 0.16898; val_mejor: 0.16569
- **Notas:** Modelo B (300 act.).

### 06 · `20261118_152223` — ✅ completado

- **Notebook fuente:** `06_Diagnostico_Condicionamiento.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/diagnostico_condicionamiento/20261118_152223/06_diagnostico_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/06_Diagnostico_Condicionamiento__20261118_152223.ipynb`
- **Resultados:** `~modelos/resultados/diagnostico_condicionamiento/20261118_152223`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 11/11 celdas ejecutadas, 11 con salida, 0 errores, 3 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** sens_upstream_%: 16.8; sens_lora_%: 27.4
- **Notas:** Resumen en resumen_diagnostico.json. Detectó que los nombres de categoría no condicionan a CLIP.

### 07 · `20261127_143133_validacion` — ⚠️ incompleto

- **Notebook fuente:** `07_Entrenamiento_LoRA_Prompts_Descriptivos.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/piloto_prompts_descriptivos/20261127_143133_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** —
- **Notas:** Fallo temprano: solo config.json y prompts; carpeta de LoRA vacía.

### 07 · `20261127_143217_validacion` — ✅ completado

- **Notebook fuente:** `07_Entrenamiento_LoRA_Prompts_Descriptivos.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/piloto_prompts_descriptivos/20261127_143217_validacion/07_validacion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/07_LoRA_Prompts_Descriptivos__20261127_143217_validacion.ipynb`
- **Resultados:** `~modelos/resultados/piloto_prompts_descriptivos/20261127_143217_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_143217_validacion`
- **Verificación de salidas:** 22/22 celdas ejecutadas, 22 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Prueba de integración (4 act.).

### 07 · `20261127_144344` — ✅ completado

- **Notebook fuente:** `07_Entrenamiento_LoRA_Prompts_Descriptivos.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/piloto_prompts_descriptivos/20261127_144344/07_entrenamiento_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/07_LoRA_Prompts_Descriptivos__20261127_144344.ipynb`
- **Resultados:** `~modelos/resultados/piloto_prompts_descriptivos/20261127_144344`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_144344`
- **Verificación de salidas:** 22/22 celdas ejecutadas, 22 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** actualizaciones: 600; mejor_paso: 600; val_mejor: 0.16522; sens_val_A_upstream_%: 16.8; sens_val_B_nombres_300_%: 27.4; sens_val_C300_descriptivo_%: 62.1; sens_val_C_descriptivo_%: 77.9
- **Notas:** **Modelo C** (elegido). Adaptador: mejor/.

### 08 · `20261127_182535_validacion` — ⚠️ incompleto

- **Notebook fuente:** `08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/motiflora_tokens_clase/20261127_182535_validacion`
- **Checkpoints / adaptadores:** `~modelos/embeddings/motiflora_tokens_clase/20261127_182535_validacion`
- **Verificación de salidas:** —
- **Notas:** Prueba de integración fallida: el bucle terminó (resultado_entrenamiento.json) pero sin resumen.json ni notebook ejecutado.

### 08 · `20261127_182601_validacion` — ⚠️ incompleto

- **Notebook fuente:** `08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/motiflora_tokens_clase/20261127_182601_validacion`
- **Checkpoints / adaptadores:** `~modelos/embeddings/motiflora_tokens_clase/20261127_182601_validacion`
- **Verificación de salidas:** —
- **Notas:** Prueba de integración fallida: el bucle terminó (resultado_entrenamiento.json) pero sin resumen.json ni notebook ejecutado.

### 08 · `20261127_183749_validacion` — ⚠️ incompleto

- **Notebook fuente:** `08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/motiflora_tokens_clase/20261127_183749_validacion`
- **Checkpoints / adaptadores:** `~modelos/embeddings/motiflora_tokens_clase/20261127_183749_validacion`
- **Verificación de salidas:** —
- **Notas:** Prueba de integración fallida: el bucle terminó (resultado_entrenamiento.json) pero sin resumen.json ni notebook ejecutado.

### 08 · `20261127_184726_validacion` — ✅ completado

- **Notebook fuente:** `08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/motiflora_tokens_clase/20261127_184726_validacion/08_validacion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/08_Embeddings_Aprendibles__20261127_184726_validacion.ipynb`
- **Resultados:** `~modelos/resultados/motiflora_tokens_clase/20261127_184726_validacion`
- **Checkpoints / adaptadores:** `~modelos/embeddings/motiflora_tokens_clase/20261127_184726_validacion`
- **Verificación de salidas:** 22/22 celdas ejecutadas, 22 con salida, 0 errores, 0 imágenes incrustadas, 3 figuras anexadas
- **Notas:** Prueba de integración válida.

### 08 · `20261127_185636` — ✅ completado

- **Notebook fuente:** `08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/motiflora_tokens_clase/20261127_185636/08_entrenamiento_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/08_Embeddings_Aprendibles__20261127_185636.ipynb`
- **Resultados:** `~modelos/resultados/motiflora_tokens_clase/20261127_185636`
- **Checkpoints / adaptadores:** `~modelos/embeddings/motiflora_tokens_clase/20261127_185636`
- **Verificación de salidas:** 22/22 celdas ejecutadas, 22 con salida, 0 errores, 0 imágenes incrustadas, 16 figuras anexadas
- **Métricas principales:** actualizaciones: 300; mejor_paso: 250; sens_val_A_upstream_%: 28.4; sens_val_B_nombres_300_%: 37.9; sens_val_C_descriptivo_%: 77.9; sens_val_D0_tokens_ini_%: 70.5; sens_val_D_tokens_%: 80.0
- **Notas:** Modelo D (C + tokens). No sustituye a C.

### 09 · `20261129_141450` — ✅ completado

- **Notebook fuente:** `09_Diagnostico_Augmentation_Estructural.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/diagnostico_augmentation/20261129_141450/09_diagnostico_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/09_Diagnostico_Augmentation__20261129_141450.ipynb`
- **Resultados:** `~modelos/resultados/diagnostico_augmentation/20261129_141450`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 18/18 celdas ejecutadas, 18 con salida, 0 errores, 0 imágenes incrustadas, 15 figuras anexadas
- **Métricas principales:** region_central_garantizada: 0.643; estructura_objetivo_menos_controles: -0.005; decision: no ejecutar 10; conservar C
- **Notas:** Un primer intento en la misma carpeta falló al arrancar (FileExistsError creado por nbconvert, carpeta vacía, sin salidas que conservar); se reutilizó la carpeta vacía. La sección «Revisión visual (Claude)» de resumen_tecnico.md corrige el falso positivo de la regla automática.

### 11 · `20261129_143300` — ✅ completado

- **Notebook fuente:** `11_Evaluacion_Modelo_Generativo.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/evaluacion_final/20261129_143300/11_evaluacion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/11_Evaluacion_Final__20261129_143300.ipynb`
- **Resultados:** `~modelos/resultados/evaluacion_final/20261129_143300`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 19/19 celdas ejecutadas, 19 con salida, 0 errores, 0 imágenes incrustadas, 23 figuras anexadas
- **Métricas principales:** sens_test_A_%: 31.0; sens_test_B_%: 43.0; sens_test_C_%: 70.0; sens_test_D_%: 72.0; knn_C_%: 31.4; memorizacion: 0/280
- **Notas:** Test usado UNA vez (protocolo congelado; ver protocolo_congelado.json). Figuras guardadas como PNG y anexadas a la copia.

### 11b · `20261129_160055` — ✅ completado

- **Notebook fuente:** `11b_Validacion_Visual_Modelo_C.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/validacion_visual/20261129_160055/11b_Validacion_Visual_Modelo_C_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/11b_Validacion_Visual_Modelo_C__20261129_160055.ipynb`
- **Resultados:** `~modelos/resultados/validacion_visual/20261129_160055`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_144344/mejor`
- **Verificación de salidas:** 10/10 celdas ejecutadas, 10 con salida, 0 errores, 9 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes_revisables: 70; sens_test_C_%: 70.0; knn_hog_C_%: 31.4; clipscore: no disponible (requiere descarga); lpips: no disponible (requiere instalación); evaluacion_humana: pendiente
- **Notas:** Material para evaluación humana; sin generación ni test nuevo

### 13 · `20261129_161634` — ❌ fallido

- **Notebook fuente:** `13_Evaluacion_Novedad_Memorizacion.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/evaluacion_novedad/20261129_161634/13_Evaluacion_Novedad_Memorizacion__20261129_161634__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/13_Evaluacion_Novedad_Memorizacion__20261129_161634__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/evaluacion_novedad/20261129_161634`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_144344/mejor`
- **Verificación de salidas:** 6/14 celdas ejecutadas, 6 con salida, 1 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Novedad y memorización de C; calibración con controles de train/val; sin test · ERROR: NotImplementedError: can only perform ops with 1-d structures

### 13 · `20261129_162032` — ✅ completado

- **Notebook fuente:** `13_Evaluacion_Novedad_Memorizacion.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/evaluacion_novedad/20261129_162032/13_Evaluacion_Novedad_Memorizacion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/13_Evaluacion_Novedad_Memorizacion__20261129_162032.ipynb`
- **Resultados:** `~modelos/resultados/evaluacion_novedad/20261129_162032`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_144344/mejor`
- **Verificación de salidas:** 14/14 celdas ejecutadas, 14 con salida, 0 errores, 8 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** generadas_analizadas: 70; comparaciones: 489440; detector_principal: ssim; TPR_principal_%: 20.0; marcadas_fiables: 0; marcadas_cualquiera: 0
- **Notas:** Novedad y memorización de C; reejecución tras corregir incompatibilidad pandas 3 (ver 20261129_161634 FALLIDO) · Sus umbrales no detectan copias recortadas/giradas; ver 13b 20261129_163358.

### 13b · `20261129_162833` — ✅ completado

- **Notebook fuente:** `13b_Deteccion_Copias_Alineacion.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/evaluacion_novedad_alineada/20261129_162833/13b_Deteccion_Copias_Alineacion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/13b_Deteccion_Copias_Alineacion__20261129_162833.ipynb`
- **Resultados:** `~modelos/resultados/evaluacion_novedad_alineada/20261129_162833`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_144344/mejor`
- **Verificación de salidas:** 9/9 celdas ejecutadas, 9 con salida, 0 errores, 6 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** pares_duplicados_train: 8; detector_principal: ncc_alineada_z; TPR_principal_%: 5.8; detectores_fiables: 0; marcadas_fiables: 0; marcadas_cualquiera: 0
- **Notas:** Complemento del 13: NCC con búsqueda de alineación, puntuación z, auditoría de duplicados de train; sin test · Primera versión; sustituida en el informe por 20261129_163358 (añade comparación sin umbral).

### 13b · `20261129_163358` — ✅ completado

- **Notebook fuente:** `13b_Deteccion_Copias_Alineacion.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/evaluacion_novedad_alineada/20261129_163358/13b_Deteccion_Copias_Alineacion_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/13b_Deteccion_Copias_Alineacion__20261129_163358.ipynb`
- **Resultados:** `~modelos/resultados/evaluacion_novedad_alineada/20261129_163358`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_144344/mejor`
- **Verificación de salidas:** 11/11 celdas ejecutadas, 11 con salida, 0 errores, 8 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** pares_duplicados_train: 8; detector_principal: ncc_alineada_z; TPR_principal_%: 5.8; detectores_fiables: 0; marcadas_fiables: 0; marcadas_cualquiera: 0; ncc_gen_max: 0.56; ncc_val_mediana: 0.607; AUC_copias_tf_train+vae_vs_gen_ncc: 1.0; %copias_tf_train+vae_sobre_gen_max_ncc: 100.0
- **Notas:** Versión ampliada con comparación sin umbral y revisión de negativos (sustituye en el informe a 20261129_162833, que se conserva) · EJECUCIÓN DE REFERENCIA para la conclusión de memorización; revisión visual añadida a resumen_tecnico.md.

### 14 · `20261129_164733` — ✅ completado

- **Notebook fuente:** `14_Auditoria_Independencia_SSCD.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/auditoria_independencia/20261129_164733/14_Auditoria_Independencia_SSCD_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/14_Auditoria_Independencia_SSCD__20261129_164733.ipynb`
- **Resultados:** `~modelos/resultados/auditoria_independencia/20261129_164733`
- **Checkpoints / adaptadores:** `~modelos/sscd/sscd_disc_mixup.torchscript.pt`
- **Verificación de salidas:** 9/9 celdas ejecutadas, 9 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** sscd_gen_max: 0.612; sscd_val_mediana: 0.759; sscd_%copias_tf_train+vae_sobre_gen_max: 100.0; pares_val_train: 93; val_con_candidato: 28; pares_train_train: 473; revision_visual: pendiente (decisiones en archivo aparte)
- **Notas:** SSCD (originalidad) + candidatos a misma pieza; decisión visual en archivo aparte; sin test

### 14b · `20261129_165700` — ✅ completado

- **Notebook fuente:** `14b_Sensibilidad_Validacion_Auditada.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/validacion_auditada/20261129_165700/14b_Sensibilidad_Validacion_Auditada_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/14b_Sensibilidad_Validacion_Auditada__20261129_165700.ipynb`
- **Resultados:** `~modelos/resultados/validacion_auditada/20261129_165700`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 5/5 celdas ejecutadas, 5 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_misma_pieza: 15; val_dudoso: 11; val_indep_estricto_n: 69; sens_C_completo_%: 77.9; sens_C_estricto_%: 75.4; sens_A_estricto_%: 23.2
- **Notas:** Manifiesto auditado (archivo nuevo) + métricas de val por subconjunto; NO es validación independiente nueva; sin test

### 15 · `20261129_170342` — ✅ completado

- **Notebook fuente:** `15_Evidencias_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/reagrupacion_pieza/20261129_170342/15_Evidencias_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/15_Evidencias_Por_Pieza__20261129_170342.ipynb`
- **Resultados:** `~modelos/resultados/reagrupacion_pieza/20261129_170342`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 7/7 celdas ejecutadas, 7 con salida, 0 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** pares_E3_revision: 168; componentes_auto: 378; mayor_componente_auto: 12; mayor_componente_con_E3: 38
- **Notas:** Evidencias de misma pieza entre 1069 imágenes (incl. test histórico solo para documentar); revisión visual en archivos aparte

### 15b · `20261129_170901` — ✅ completado

- **Notebook fuente:** `15b_Manifiesto_v3_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/manifiesto_v3/20261129_170901/15b_Manifiesto_v3_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/15b_Manifiesto_v3_Por_Pieza__20261129_170901.ipynb`
- **Resultados:** `~modelos/resultados/manifiesto_v3/20261129_170901`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 8/8 celdas ejecutadas, 8 con salida, 0 errores, 6 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** piezas: 296; bloques: 274; train_v3: 657; val_v3: 129; reservado: 283; test_hist_misma_pieza_train: 46; val_v3_en_train_de_C: 114
- **Notas:** Manifiesto v3 por pieza física; v2 intacto; test histórico reservado · PENDIENTE: decidir regla de reserva (A conservadora deja talin con 63 imágenes; B solo piezas confirmadas).

### 16 · `20261129_172136` — ⚠️ incompleto

- **Notebook fuente:** `16_Manifiesto_v3_Definitivo.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/manifiesto_v3_definitivo/20261129_172136/16_Manifiesto_v3_Definitivo_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/16_Manifiesto_v3_Definitivo__20261129_172136.ipynb`
- **Resultados:** `~modelos/resultados/manifiesto_v3_definitivo/20261129_172136`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 10/10 celdas ejecutadas, 10 con salida, 0 errores, 3 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** train_img: 730; val_img: 149; train_piezas: 211; val_piezas: 41; reservadas: 185; cuarentena: 5; integridad_ok: True
- **Notas:** Manifiesto v3 definitivo, regla B controlada; PZ0118 en cuarentena; integridad verificada · NO APTO: la revisión por pieza encontró 11 piezas de val que son la misma tela que train (bajo los umbrales) y 14 dudosas; solo 16 piezas de val limpias.

### 17 · `20261129_172756` — ✅ completado

- **Notebook fuente:** `17_Depuracion_Validacion_Revision.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/depuracion_validacion/20261129_172756/17_Depuracion_Validacion_Revision_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/17_Depuracion_Validacion_Revision__20261129_172756.ipynb`
- **Resultados:** `~modelos/resultados/depuracion_validacion/20261129_172756`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/3 celdas ejecutadas, 3 con salida, 0 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** transferidas: 25; val_limpias_a_revisar: 16; candidatas: 40
- **Notas:** Material de revisión (opción A): transferencias, val limpias k=8, candidatas

### 17 · `20261129_172927` — ✅ completado

- **Notebook fuente:** `17_Depuracion_Validacion_Revision.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/depuracion_validacion/20261129_172927/17_Depuracion_Validacion_Revision_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/17_Depuracion_Validacion_Ronda2__20261129_172927.ipynb`
- **Resultados:** `~modelos/resultados/depuracion_validacion/20261129_172927`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/3 celdas ejecutadas, 3 con salida, 0 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** transferidas: 25; val_limpias_a_revisar: 16; candidatas: 27
- **Notas:** Ronda 2 de candidatas (excluye las 40 de la ronda 1)

### 18 · `20261129_173215` — ❌ fallido

- **Notebook fuente:** `18_Manifiesto_v3_1_Validacion_Depurada.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/manifiesto_v3_1/20261129_173215/18_Manifiesto_v3_1_Validacion_Depurada__20261129_173215__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/18_Manifiesto_v3_1__20261129_173215__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/manifiesto_v3_1/20261129_173215`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/7 celdas ejecutadas, 3 con salida, 1 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Validación depurada (opción A); pendiente revisión del usuario · ERROR: AssertionError: {'bloques_en_train_y_val': 0, 'piezas_en_train_y_val': 0, 'pares_E0_E2_cruzando': 0, 'pares_E3_cruzando (cualquier decisión)': 0, 'relaciones_misma_o_dudoso_revision_por_pieza_cruzando': 1, 'imagenes_test_hist_en_train_val': 0, 'piezas_test_hist_en_train_val': 0, 'pieza_conflicto_etiqueta_en_train_val': 0, 'piezas_con_mas_de_una_clase_en_train_val': 0}

### 18 · `20261129_194241` — ❌ fallido

- **Notebook fuente:** `18_Manifiesto_v3_1_Validacion_Depurada.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/manifiesto_v3_1/20261129_194241/18_Manifiesto_v3_1_Validacion_Depurada__20261129_194241__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/18_Manifiesto_v3_1__20261129_194241__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/manifiesto_v3_1/20261129_194241`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/7 celdas ejecutadas, 3 con salida, 1 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Validación depurada (opción A) con corrección PZ0210; pendiente revisión del usuario · ERROR: AssertionError: {'bloques_en_train_y_val': 0, 'piezas_en_train_y_val': 0, 'pares_E0_E2_cruzando': 0, 'pares_E3_cruzando (cualquier decisión)': 0, 'relaciones_misma_o_dudoso_revision_por_pieza_cruzando': 1, 'imagenes_test_hist_en_train_val': 0, 'piezas_test_hist_en_train_val': 0, 'pieza_conflicto_etiqueta_en_train_val': 0, 'piezas_con_mas_de_una_clase_en_train_val': 0}

### 18 · `20261129_194301` — ❌ fallido

- **Notebook fuente:** `18_Manifiesto_v3_1_Validacion_Depurada.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/manifiesto_v3_1/20261129_194301/18_Manifiesto_v3_1_Validacion_Depurada__20261129_194301__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/18_Manifiesto_v3_1__20261129_194301__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/manifiesto_v3_1/20261129_194301`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/7 celdas ejecutadas, 3 con salida, 1 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Validación depurada (opción A) con corrección PZ0210; pendiente revisión del usuario · ERROR: AssertionError: {'bloques_en_train_y_val': 0, 'piezas_en_train_y_val': 0, 'pares_E0_E2_cruzando': 0, 'pares_E3_cruzando (cualquier decisión)': 0, 'relaciones_misma_o_dudoso_revision_por_pieza_cruzando': 1, 'imagenes_test_hist_en_train_val': 0, 'piezas_test_hist_en_train_val': 0, 'pieza_conflicto_etiqueta_en_train_val': 0, 'piezas_con_mas_de_una_clase_en_train_val': 0}

### 18 · `20261129_194341` — ✅ completado

- **Notebook fuente:** `18_Manifiesto_v3_1_Validacion_Depurada.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/manifiesto_v3_1/20261129_194341/18_Manifiesto_v3_1_Validacion_Depurada_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/18_Manifiesto_v3_1__20261129_194341.ipynb`
- **Resultados:** `~modelos/resultados/manifiesto_v3_1/20261129_194341`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 7/7 celdas ejecutadas, 7 con salida, 0 errores, 3 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** train_img: 779; val_img: 100; val_piezas: 28; transferidas: 26; nuevas_val: 13; talin_val_piezas: 1; revision_usuario: pendiente
- **Notas:** Validación depurada (opción A) con corrección PZ0210; pendiente revisión del usuario · Integridad automática 0/0. PENDIENTE: el usuario debe verificar PZ0026, PZ0167, PZ0079 y PZ0240 y los 41 dudosos. Ejecuciones fallidas previas conservadas (PZ0210; CSV mal delimitado). · SUSTITUIDO por 20261129_195108 tras la revisión del usuario y la 18b.

### 18 · `20261129_195108` — ✅ completado

- **Notebook fuente:** `18_Manifiesto_v3_1_Validacion_Depurada.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/manifiesto_v3_1/20261129_195108/18_Manifiesto_v3_1_Validacion_Depurada_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/18_Manifiesto_v3_1__20261129_195108.ipynb`
- **Resultados:** `~modelos/resultados/manifiesto_v3_1/20261129_195108`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 7/7 celdas ejecutadas, 7 con salida, 0 errores, 3 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** train_img: 804; val_img: 75; val_piezas: 22; transferidas: 30; nuevas_val: 11; talin_val_piezas: 1; revision_usuario: pendiente
- **Notas:** v3.1 con decisiones del usuario (PZ0026, PZ0167, PZ0079, PZ0240) y de Claude 18b (PZ0273, PZ0063) → train · VERSIÓN VIGENTE: val 22 piezas/75 imágenes verificadas; apta solo para línea base exploratoria.

### 18b · `20261129_194943` — ✅ completado

- **Notebook fuente:** `18b_Revision_Resolucion_Original.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/revision_resolucion_original/20261129_194943/18b_Revision_Resolucion_Original_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/18b_Revision_Resolucion_Original__20261129_194943.ipynb`
- **Resultados:** `~modelos/resultados/revision_resolucion_original/20261129_194943`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 1/1 celdas ejecutadas, 1 con salida, 0 errores, 6 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** piezas_revisadas: 6
- **Notas:** Revisión a 244 px de 6 piezas de val

### 19 · `20261129_195634_validacion` — ❌ fallido

- **Notebook fuente:** `19_Linea_Base_C_v3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/linea_base_c_v3/20261129_195634_validacion/19_Linea_Base_C_v3__20261129_195634_validacion__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/19_Linea_Base_C_v3__20261129_195634_validacion__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/linea_base_c_v3/20261129_195634_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/linea_base_c_v3/20261129_195634_validacion`
- **Verificación de salidas:** 11/23 celdas ejecutadas, 11 con salida, 1 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Prueba de integración (4 act.) · ERROR: IndexError: tensors used as indices must be long, int, byte or bool tensors

### 19 · `20261129_195718_validacion` — ❌ fallido

- **Notebook fuente:** `19_Linea_Base_C_v3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/linea_base_c_v3/20261129_195718_validacion/19_Linea_Base_C_v3__20261129_195718_validacion__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/19_Linea_Base_C_v3__20261129_195718_validacion__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/linea_base_c_v3/20261129_195718_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/linea_base_c_v3/20261129_195718_validacion`
- **Verificación de salidas:** 20/23 celdas ejecutadas, 20 con salida, 1 errores, 3 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Prueba de integración (4 act.), tras corregir idx_piloto float · ERROR: MergeError: Not allowed to merge between different levels. (2 levels on the left, 1 on the right)

### 19 · `20261129_200652_validacion` — ✅ completado

- **Notebook fuente:** `19_Linea_Base_C_v3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/linea_base_c_v3/20261129_200652_validacion/19_Linea_Base_C_v3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/19_Linea_Base_C_v3__20261129_200652_validacion.ipynb`
- **Resultados:** `~modelos/resultados/linea_base_c_v3/20261129_200652_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/linea_base_c_v3/20261129_200652_validacion`
- **Verificación de salidas:** 23/23 celdas ejecutadas, 23 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.1689738780260086; paso_mejor: 4
- **Notas:** Prueba de integración (4 act.)

### 19 · `20261129_201632` — ✅ completado

- **Notebook fuente:** `19_Linea_Base_C_v3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/linea_base_c_v3/20261129_201632/19_Linea_Base_C_v3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/19_Linea_Base_C_v3__20261129_201632.ipynb`
- **Resultados:** `~modelos/resultados/linea_base_c_v3/20261129_201632`
- **Checkpoints / adaptadores:** `~modelos/lora/linea_base_c_v3/20261129_201632`
- **Verificación de salidas:** 23/23 celdas ejecutadas, 23 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_eps_mejor: 0.16507; paso_mejor: 600; sens_val_%: 58.7; knn_hog_%: 34.3; diversidad_hog: 0.646
- **Notas:** Línea base exploratoria C_v3 (600 act., hiperparámetros del 07, partición v3.1 congelada) · LÍNEA BASE C_v3 VIGENTE. Adaptador: lora/linea_base_c_v3/20261129_201632/mejor.

### 20 · `20261202_115043_validacion` — ❌ fallido

- **Notebook fuente:** `20_Diagnostico_Prompts_Estructurales_Cv3.ipynb`
- **Notebook ejecutado (original):** `notebooks_ejecutados/fallidos/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115043_validacion__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115043_validacion__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/diagnostico_prompts_estructurales/20261202_115043_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 1/15 celdas ejecutadas, 1 con salida, 1 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Prueba de integración (3 clases × 3 variantes × 2 semillas) · ERROR: AssertionError: C/sese_weor menciona un color: a few large angular figures spread far apart, each with radiating arms ending in hooks, zigzag and stepped outlines, small hooked ornaments scattered in the plain background between them

### 20 · `20261202_115058_validacion` — ❌ fallido

- **Notebook fuente:** `20_Diagnostico_Prompts_Estructurales_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/diagnostico_prompts_estructurales/20261202_115058_validacion/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115058_validacion__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115058_validacion__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/diagnostico_prompts_estructurales/20261202_115058_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 14/15 celdas ejecutadas, 14 con salida, 1 errores, 11 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** knn_hog_geo_%: {'A': 50.0, 'B': 50.0, 'C': 50.0, 'C_v3_nb19': 50.0}; knn_hog_fig_%: {'A': 0.0, 'B': 0.0, 'C': 0.0, 'C_v3_nb19': 0.0}; corr_geo_geo: {'A': 0.519, 'B': 0.586, 'C': 0.608, 'C_v3_nb19': 0.515}; purpura_geo_%: {'A': 50.18, 'B': 45.5, 'C': 42.41, 'C_v3_nb19': 50.18}; purpura_geo_real_train_%: 2.85; diversidad_hog_geo: {'A': 0.46, 'B': 0.68, 'C': 0.58, 'C_v3_nb19': 0.46}; s_por_imagen: 3.44; repro_A_vs_nb19_dif_media: 2.57; criterio_auto_B: False; criterio_auto_C: False; imagenes: 18; evaluacion_humana: pendiente (plantillas vacías)
- **Notas:** Prueba de integración (3 clases × 3 variantes × 2 semillas), tras corregir la detección de colores por palabra completa · ERROR: TypeError: not enough arguments for format string

### 20 · `20261202_115339_validacion` — ✅ completado

- **Notebook fuente:** `20_Diagnostico_Prompts_Estructurales_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/diagnostico_prompts_estructurales/20261202_115339_validacion/20_Diagnostico_Prompts_Estructurales_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115339_validacion.ipynb`
- **Resultados:** `~modelos/resultados/diagnostico_prompts_estructurales/20261202_115339_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 15/15 celdas ejecutadas, 15 con salida, 0 errores, 11 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** knn_hog_geo_%: {'A': 50.0, 'B': 50.0, 'C': 50.0, 'C_v3_nb19': 50.0}; knn_hog_fig_%: {'A': 0.0, 'B': 0.0, 'C': 0.0, 'C_v3_nb19': 0.0}; corr_geo_geo: {'A': 0.519, 'B': 0.586, 'C': 0.608, 'C_v3_nb19': 0.515}; purpura_geo_%: {'A': 50.18, 'B': 45.5, 'C': 42.41, 'C_v3_nb19': 50.18}; purpura_geo_real_train_%: 2.85; diversidad_hog_geo: {'A': 0.46, 'B': 0.68, 'C': 0.58, 'C_v3_nb19': 0.46}; s_por_imagen: 3.42; repro_A_vs_nb19_dif_media: 2.57; criterio_auto_B: False; criterio_auto_C: False; imagenes: 18; evaluacion_humana: pendiente (plantillas vacías)
- **Notas:** Prueba de integración (3 clases × 3 variantes × 2 semillas), tras corregir el formato del resumen

### 20 · `20261202_115539` — ✅ completado

- **Notebook fuente:** `20_Diagnostico_Prompts_Estructurales_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/diagnostico_prompts_estructurales/20261202_115539/20_Diagnostico_Prompts_Estructurales_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/20_Diagnostico_Prompts_Estructurales_Cv3__20261202_115539.ipynb`
- **Resultados:** `~modelos/resultados/diagnostico_prompts_estructurales/20261202_115539`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 15/15 celdas ejecutadas, 15 con salida, 0 errores, 19 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** knn_hog_geo_%: {'A': 25.0, 'B': 30.0, 'C': 25.0, 'C_v3_nb19': 25.0}; knn_hog_fig_%: {'A': 40.0, 'B': 26.67, 'C': 33.33, 'C_v3_nb19': 40.0}; corr_geo_geo: {'A': 0.591, 'B': 0.567, 'C': 0.638, 'C_v3_nb19': 0.591}; purpura_geo_%: {'A': 33.43, 'B': 34.82, 'C': 28.8, 'C_v3_nb19': 33.47}; purpura_geo_real_train_%: 6.06; diversidad_hog_geo: {'A': 0.57, 'B': 0.64, 'C': 0.6, 'C_v3_nb19': 0.57}; s_por_imagen: 3.56; repro_A_vs_nb19_dif_media: 1.8; criterio_auto_B: False; criterio_auto_C: False; imagenes: 105; evaluacion_humana: pendiente (plantillas vacías)
- **Notas:** Diagnóstico de prompts estructurales A/B/C sobre C_v3 (105 imágenes, solo inferencia; evaluación humana pendiente)

### 21 · `20261202_193504_validacion` — ❌ fallido

- **Notebook fuente:** `21_Entrenamiento_Captions_Estructurales.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp21_entrenamiento_captions/20261202_193504_validacion/21_Entrenamiento_Captions_Estructurales__20261202_193504_validacion__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21_Entrenamiento_Captions_Estructurales__20261202_193504_validacion__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/exp21_entrenamiento_captions/20261202_193504_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/exp21_captions_estructurales/20261202_193504_validacion`
- **Verificación de salidas:** 23/26 celdas ejecutadas, 23 con salida, 1 errores, 11 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Prueba de integración (4 act.) del exp. 21 con captions v5 · ERROR: IndexError: list index out of range

### 21 · `20261202_194615_validacion` — ✅ completado

- **Notebook fuente:** `21_Entrenamiento_Captions_Estructurales.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp21_entrenamiento_captions/20261202_194615_validacion/21_Entrenamiento_Captions_Estructurales_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21_Entrenamiento_Captions_Estructurales__20261202_194615_validacion.ipynb`
- **Resultados:** `~modelos/resultados/exp21_entrenamiento_captions/20261202_194615_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/exp21_captions_estructurales/20261202_194615_validacion`
- **Verificación de salidas:** 26/26 celdas ejecutadas, 26 con salida, 0 errores, 12 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor_P_A: 0.16896933317184448; paso_mejor: 4; paso_final: 4; knn_geo_P_A_C_v3: 25.0; knn_geo_P_A_E21: 50.0; knn_geo_P_E21_C_v3: 50.0; knn_geo_P_E21_E21: 25.0; corr_geo_P_A_C_v3: 0.571; corr_geo_P_A_E21: 0.431; corr_geo_P_E21_C_v3: 0.638; corr_geo_P_E21_E21: 0.401; evaluacion_humana: pendiente
- **Notas:** Prueba de integración (4 act.) del exp. 21 con captions v5

### 21 · `20261202_195715` — ✅ completado

- **Notebook fuente:** `21_Entrenamiento_Captions_Estructurales.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp21_entrenamiento_captions/20261202_195715/21_Entrenamiento_Captions_Estructurales_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21_Entrenamiento_Captions_Estructurales__20261202_195715.ipynb`
- **Resultados:** `~modelos/resultados/exp21_entrenamiento_captions/20261202_195715`
- **Checkpoints / adaptadores:** `~modelos/lora/exp21_captions_estructurales/20261202_195715`
- **Verificación de salidas:** 26/26 celdas ejecutadas, 26 con salida, 0 errores, 12 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor_P_A: 0.16510872542858124; paso_mejor: 600; paso_final: 600; knn_geo_P_A_C_v3: 25.0; knn_geo_P_A_E21: 27.5; knn_geo_P_E21_C_v3: 35.0; knn_geo_P_E21_E21: 22.5; corr_geo_P_A_C_v3: 0.582; corr_geo_P_A_E21: 0.607; corr_geo_P_E21_C_v3: 0.58; corr_geo_P_E21_E21: 0.581; evaluacion_humana: pendiente
- **Notas:** Exp. 21 exploratorio: C_v3 con captions estructurales v5 (SHA adc48fe3…); 600 act.; única variable: texto de train. Autorizado por el usuario 2026-12-02. · CERRADO 2026-12-02: E21 no mejoró claramente las 4 geométricas; val ε-MSE prácticamente idéntica (0,16511 frente a 0,16507); la sensibilidad no aumentó (54,7 % frente a 58,7 %); persiste el sesgo púrpura; las figurativas se conservan; sin copias detectables. C_v3 sigue como línea base; E21 queda como exploratorio. Evaluación ciega pendiente. Ver exp21_analisis/20261202_213821/CIERRE_EXPERIMENTO_21.md

### 21a · `20261202_120843` — ⚠️ incompleto

- **Notebook fuente:** `21a_Auditoria_Estructural_Train.ipynb`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `notebooks_ejecutados/en_curso/21a_Auditoria_Estructural_Train__20261202_120843__EN_CURSO.ipynb`
- **Resultados:** `~modelos/resultados/auditoria_captions_estructurales/20261202_120843`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** —
- **Notas:** Auditoría estructural de train v3.1 (piezas, paletas, descriptores, hojas de contacto) para captions del exp. 21 · INTERRUMPIDA (proceso inexistente); notebook parcial conservado

### 21a · `20261202_120850_validacion` — ✅ completado

- **Notebook fuente:** `21a_Auditoria_Estructural_Train.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/auditoria_captions_estructurales/20261202_120850_validacion/21a_Auditoria_Estructural_Train_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21a_Auditoria_Estructural_Train__20261202_120850_validacion.ipynb`
- **Resultados:** `~modelos/resultados/auditoria_captions_estructurales/20261202_120850_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 8/8 celdas ejecutadas, 8 con salida, 0 errores, 7 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** geo_piezas: 4; geo_imagenes: 29; piezas_desproporcionadas: 4; talin_top1_%: 100.0; purpura_real_train_%: 6.95; hojas_contacto: 4
- **Notas:** Prueba de integración (1 pieza por clase geométrica)

### 21a · `20261202_120906` — ✅ completado

- **Notebook fuente:** `21a_Auditoria_Estructural_Train.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/auditoria_captions_estructurales/20261202_120906/21a_Auditoria_Estructural_Train_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21a_Auditoria_Estructural_Train__20261202_120906.ipynb`
- **Resultados:** `~modelos/resultados/auditoria_captions_estructurales/20261202_120906`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 8/8 celdas ejecutadas, 8 con salida, 0 errores, 20 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** geo_piezas: 129; geo_imagenes: 456; piezas_desproporcionadas: 14; talin_top1_%: 20.2; purpura_real_train_%: 4.37; hojas_contacto: 17
- **Notas:** Auditoría estructural de train v3.1 (piezas, paletas, descriptores, hojas de contacto) para captions del exp. 21

### 21b · `20261202_121750_validacion` — ✅ completado

- **Notebook fuente:** `21b_Captions_Estructurales.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales/20261202_121750_validacion/21b_Captions_Estructurales_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21b_Captions_Estructurales__20261202_121750_validacion.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales/20261202_121750_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 12/12 celdas ejecutadas, 11 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes_captionadas: 38; geo_imagenes: 29; geo_piezas: 4; excepciones_por_imagen: 0; captions_distintos: 7; tokens_max: 51; conf_baja_imagenes: 0; fotos_a_revisar: 3; verificado_humano: no; listo_para_entrenar: pendiente de revisión humana y autorización
- **Notas:** Prueba de integración (1 pieza por clase geométrica)

### 21b · `20261202_121812` — ❌ fallido

- **Notebook fuente:** `21b_Captions_Estructurales.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales/20261202_121812/21b_Captions_Estructurales__20261202_121812__FALLIDO.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21b_Captions_Estructurales__20261202_121812__FALLIDO.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales/20261202_121812`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/12 celdas ejecutadas, 3 con salida, 1 errores, 0 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Captions estructurales v1 del exp. 21 (propuestos por Claude, no verificados), control de calidad, prompts de evaluación congelados y diseño del entrenamiento · ERROR: AssertionError: La anotación tiene errores: corrígelos en captions_exp21/ y vuelve a ejecutar

### 21b · `20261202_121830` — ✅ completado

- **Notebook fuente:** `21b_Captions_Estructurales.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales/20261202_121830/21b_Captions_Estructurales_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21b_Captions_Estructurales__20261202_121830.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales/20261202_121830`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 12/12 celdas ejecutadas, 12 con salida, 0 errores, 23 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes_captionadas: 804; geo_imagenes: 456; geo_piezas: 129; excepciones_por_imagen: 28; captions_distintos: 71; tokens_max: 57; conf_baja_imagenes: 29; fotos_a_revisar: 39; verificado_humano: no; listo_para_entrenar: pendiente de revisión humana y autorización
- **Notas:** Captions estructurales v1 del exp. 21 (propuestos por Claude, no verificados), tras corregir 4 ids cortos mal leídos; control de calidad, prompts de evaluación congelados y diseño del entrenamiento

### 21c · `20261202_122223_validacion` — ✅ completado

- **Notebook fuente:** `21c_Revision_Dirigida_Captions.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/revision_captions/20261202_122223_validacion/21c_Revision_Dirigida_Captions_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21c_Revision_Dirigida_Captions__20261202_122223_validacion.ipynb`
- **Resultados:** `~modelos/resultados/revision_captions/20261202_122223_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 4/4 celdas ejecutadas, 4 con salida, 0 errores, 3 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** baja_confianza: 0; marcadas: 2; hojas: 3; solapadas_A_y_B: 0
- **Notas:** Prueba de integración

### 21c · `20261202_122231` — ✅ completado

- **Notebook fuente:** `21c_Revision_Dirigida_Captions.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/revision_captions/20261202_122231/21c_Revision_Dirigida_Captions_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21c_Revision_Dirigida_Captions__20261202_122231.ipynb`
- **Resultados:** `~modelos/resultados/revision_captions/20261202_122231`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 4/4 celdas ejecutadas, 4 con salida, 0 errores, 25 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** baja_confianza: 29; marcadas: 39; hojas: 25; solapadas_A_y_B: 2
- **Notas:** Hojas de revisión dirigida de captions v1 (baja confianza, marcadas, detalle por pieza, soporte talin)

### 21d · `20261202_123138_validacion` — ✅ completado

- **Notebook fuente:** `21d_Captions_v2_Revision_y_Protocolo.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales_v2/20261202_123138_validacion/21d_Captions_v2_Revision_y_Protocolo_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21d_Captions_v2_Revision_y_Protocolo__20261202_123138_validacion.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales_v2/20261202_123138_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 12/12 celdas ejecutadas, 12 con salida, 0 errores, 2 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes: 40; captions_distintos: 11; imagenes_con_caption_cambiado_vs_v1: 29; filas_anotacion_cambiadas: 22; excepciones_por_imagen: 2; ambiguas: 5; no_identificables: 2; a_revisar_por_usuario: 11; tokens_max: 59; talin_piezas_respaldan: 1/1; verificado_humano: no; listo_para_entrenar: pendiente de autorización
- **Notas:** Prueba de integración

### 21d · `20261202_123156` — ✅ completado

- **Notebook fuente:** `21d_Captions_v2_Revision_y_Protocolo.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales_v2/20261202_123156/21d_Captions_v2_Revision_y_Protocolo_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21d_Captions_v2_Revision_y_Protocolo__20261202_123156.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales_v2/20261202_123156`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 12/12 celdas ejecutadas, 12 con salida, 0 errores, 2 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes: 804; captions_distintos: 79; imagenes_con_caption_cambiado_vs_v1: 162; filas_anotacion_cambiadas: 22; excepciones_por_imagen: 38; ambiguas: 18; no_identificables: 4; a_revisar_por_usuario: 105; tokens_max: 59; talin_piezas_respaldan: 23/24; verificado_humano: no; listo_para_entrenar: pendiente de autorización
- **Notas:** Captions v2 (revisión dirigida de Claude, no verificados), plantilla de revisión humana, prompts de evaluación v2 congelados y protocolo de comparación con C_v3

### 21e · `20261202_181407` — ✅ completado

- **Notebook fuente:** `21e_Captions_v3_Provisionales.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales_v3/20261202_181407/21e_Captions_v3_Provisionales_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21e_Captions_v3_Provisionales__20261202_181407.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales_v3/20261202_181407`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 14/14 celdas ejecutadas, 14 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes: 804; captions_distintos: 78; imagenes_cambiadas_vs_v2: 57; propuestas_aplicadas: 105/105; conflictos: 0; pendientes_confirmacion: 18; extension_por_pieza: 9; tokens_max: 59; defectos_fotograficos: 0; verificado_humano: no; listo_para_entrenar: pendiente de confirmación y autorización
- **Notas:** Captions v3 PROVISIONALES: v2 + reglas acordadas (sin defectos fotográficos; no identificables conservadoras) + propuestas de IA (ChatGPT) sin confirmar; hoja de confirmación de 18 filas. Sin entrenamiento.

### 21f · `20261202_191541` — ✅ completado

- **Notebook fuente:** `21f_Captions_v4_Criterios_K1_K5.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales_v4/20261202_191541/21f_Captions_v4_Criterios_K1_K5_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21f_Captions_v4_Criterios_K1_K5__20261202_191541.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales_v4/20261202_191541`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 13/13 celdas ejecutadas, 13 con salida, 0 errores, 8 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes: 804; captions_distintos: 80; imagenes_cambiadas_vs_v3: 61; imagenes_cambiadas_vs_v2: 109; decisiones_18_iguales_a_ia: 14; conflictos: 0; tokens_max: 59; verificado_humano: no; listo_para_entrenar: pendiente de confirmación y autorización
- **Notas:** Captions v4 PROVISIONALES: v3 + criterios K1 (regla) y K2/K3/K5 (decisiones de Claude) del usuario; tabla de 18 decisiones y mosaicos K1-K5. Sin entrenamiento.

### 21g · `20261202_193432` — ✅ completado

- **Notebook fuente:** `21g_Captions_v5_Verificacion_Final.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/captions_estructurales_v5/20261202_193432/21g_Captions_v5_Verificacion_Final_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21g_Captions_v5_Verificacion_Final__20261202_193432.ipynb`
- **Resultados:** `~modelos/resultados/captions_estructurales_v5/20261202_193432`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 8/8 celdas ejecutadas, 8 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes: 804; captions_distintos: 80; imagenes_cambiadas_vs_v4: 24; tokens_max: 59; encuadre: 0; defectos_fotograficos: 0; colores: 0; verificado_humano: no; listo_para_entrenar: sí (autorizado; falta la comprobación de hiperparámetros en seco)
- **Notas:** Captions v5: v4 sin expresiones de encuadre (a close-up of / distant view); criterios K1–K5 y 18 decisiones aprobados provisionalmente por el usuario; verificación final antes del exp. 21.

### 21h · `20261202_213821` — ✅ completado

- **Notebook fuente:** `21h_Analisis_Exp21_vs_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp21_analisis/20261202_213821/21h_Analisis_Exp21_vs_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21h_Analisis_Exp21_vs_Cv3__20261202_213821.ipynb`
- **Resultados:** `~modelos/resultados/exp21_analisis/20261202_213821`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 12/12 celdas ejecutadas, 12 con salida, 0 errores, 24 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** knn_hog_geo_P_A_C_v3: 25.0; knn_hog_geo_P_A_E21: 27.5; knn_hog_fig_P_A_C_v3: 46.7; knn_hog_fig_P_A_E21: 53.3; corr_geo_geo_P_A_C_v3: 0.582; corr_geo_geo_P_A_E21: 0.607; diversidad_hog_geo_C_v3: 0.583; diversidad_hog_geo_E21: 0.615; purpura_geo_C_v3_%: 32.5; purpura_geo_E21_%: 35.3; purpura_geo_real_%: 6.1; val_paso_600_C_v3: 0.16507; val_paso_600_E21: 0.16511; paso_mejor_E21: 600; memorizacion_sobre_umbral: 0; evaluacion_humana: pendiente (plantillas vacías)
- **Notas:** Análisis exp. 21 (RUN 20261202_195715) frente a C_v3: comparación visual, galerías, sensibilidad, kNN-HOG, diversidad, similitud geo-geo, púrpura, memorización; plantillas ciegas vacías. · CERRADO 2026-12-02: E21 no mejoró claramente las 4 geométricas; val ε-MSE prácticamente idéntica (0,16511 frente a 0,16507); la sensibilidad no aumentó (54,7 % frente a 58,7 %); persiste el sesgo púrpura; las figurativas se conservan; sin copias detectables. C_v3 sigue como línea base; E21 queda como exploratorio. Evaluación ciega pendiente. Ver exp21_analisis/20261202_213821/CIERRE_EXPERIMENTO_21.md

### 21i · `20261202_222327` — ✅ completado

- **Notebook fuente:** `21i_Evaluacion_Ciega_Exp21.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp21_evaluacion_ciega/20261202_222327/21i_Evaluacion_Ciega_Exp21_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/21i_Evaluacion_Ciega_Exp21__20261202_222327.ipynb`
- **Resultados:** `~modelos/resultados/exp21_evaluacion_ciega/20261202_222327`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 3/3 celdas ejecutadas, 3 con salida, 0 errores, 7 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** imagenes_a_evaluar: 140; por_clase_y_modelo: 10; clave_mostrada: False; material_anterior: sustituido (ids duplicados)
- **Notas:** Material de evaluación ciega corregido (ids únicos) de las 140 imágenes C_v3 frente a E21 (P_A); sustituye al del 21h (ids duplicados). Clave no mostrada.

### 22 · `20261208_204216_validacion` — ✅ completado

- **Notebook fuente:** `22_Muestreo_Equilibrado_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp22_muestreo_pieza/20261208_204216_validacion/22_Muestreo_Equilibrado_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_204216_validacion.ipynb`
- **Resultados:** `~modelos/resultados/exp22_muestreo_pieza/20261208_204216_validacion`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 24/24 celdas ejecutadas, 24 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.16902987658977509; paso_mejor: 4; calendario: E22_a05; equivalencia_cumple: True
- **Notas:** E22 fase B: validación de integración (4 actualizaciones)

### 22 · `20261208_205159_equivalencia_cv3` — ✅ completado

- **Notebook fuente:** `22_Muestreo_Equilibrado_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp22_muestreo_pieza/20261208_205159_equivalencia_cv3/22_Muestreo_Equilibrado_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_205159_equivalencia_cv3.ipynb`
- **Resultados:** `~modelos/resultados/exp22_muestreo_pieza/20261208_205159_equivalencia_cv3`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 24/24 celdas ejecutadas, 24 con salida, 0 errores, 2 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** modo: equivalencia_cv3; calendario: C_v3; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: True; perdidas_vs_C_v3_cumple: True
- **Notas:** E22 fase C1: equivalencia con C_v3 (calendario C_v3, 55 actualizaciones)

### 22 · `20261208_205159_equivalencia_e22` — ⚠️ incompleto

- **Notebook fuente:** `22_Muestreo_Equilibrado_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp22_muestreo_pieza/20261208_205159_equivalencia_e22/22_Muestreo_Equilibrado_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_205159_equivalencia_e22.ipynb`
- **Resultados:** `~modelos/resultados/exp22_muestreo_pieza/20261208_205159_equivalencia_e22`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 24/24 celdas ejecutadas, 24 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** modo: equivalencia_e22; calendario: E22_a05; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: False; rng_vs_equivalencia_cv3_cumple: False
- **Notas:** E22 fase C2: equivalencia del RNG con calendario E22 (55 actualizaciones) · ERROR: resumen.json declara estado=equivalencia_no_superada

### 22 · `20261208_211045_equivalencia_e22` — ⚠️ incompleto

- **Notebook fuente:** `22_Muestreo_Equilibrado_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp22_muestreo_pieza/20261208_211045_equivalencia_e22/22_Muestreo_Equilibrado_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_211045_equivalencia_e22.ipynb`
- **Resultados:** `~modelos/resultados/exp22_muestreo_pieza/20261208_211045_equivalencia_e22`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 24/24 celdas ejecutadas, 24 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** modo: equivalencia_e22; calendario: E22_a05; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: False; rng_vs_equivalencia_cv3_cumple: False
- **Notas:** E22 fase C2 (repetición tras corregir la lectura de orden_color) · ERROR: resumen.json declara estado=equivalencia_no_superada

### 22 · `20261208_212034_equivalencia_e22` — ✅ completado

- **Notebook fuente:** `22_Muestreo_Equilibrado_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp22_muestreo_pieza/20261208_212034_equivalencia_e22/22_Muestreo_Equilibrado_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_212034_equivalencia_e22.ipynb`
- **Resultados:** `~modelos/resultados/exp22_muestreo_pieza/20261208_212034_equivalencia_e22`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 24/24 celdas ejecutadas, 24 con salida, 0 errores, 1 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** modo: equivalencia_e22; calendario: E22_a05; micro_pasos_registrados: 220; reproduccion_aug_fiel: True; color_aplicado_%: 79.1; cumple_todo: True; rng_vs_equivalencia_cv3_cumple: True
- **Notas:** E22 fase C2 (tercera; comparación de parámetros por texto CSV exacto)

### 22 · `20261208_212933` — ✅ completado

- **Notebook fuente:** `22_Muestreo_Equilibrado_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp22_muestreo_pieza/20261208_212933/22_Muestreo_Equilibrado_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22_Muestreo_Equilibrado_Por_Pieza__20261208_212933.ipynb`
- **Resultados:** `~modelos/resultados/exp22_muestreo_pieza/20261208_212933`
- **Checkpoints / adaptadores:** `~modelos/lora/exp22_muestreo_pieza/20261208_212933`
- **Verificación de salidas:** 24/24 celdas ejecutadas, 24 con salida, 0 errores, 5 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.1651344746351242; paso_mejor: 600; calendario: E22_a05; equivalencia_cumple: True
- **Notas:** E22 completo: C_v3 con muestreo por pieza alpha=0.5, 600 actualizaciones

### 22a · `20261202_221621` — ✅ completado

- **Notebook fuente:** `22a_Diagnostico_Muestreo_Por_Pieza.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/diagnostico_muestreo_pieza/20261202_221621/22a_Diagnostico_Muestreo_Por_Pieza_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22a_Diagnostico_Muestreo_Por_Pieza__20261202_221621.ipynb`
- **Resultados:** `~modelos/resultados/diagnostico_muestreo_pieza/20261202_221621`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 12/12 celdas ejecutadas, 12 con salida, 0 errores, 5 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** C_v3: {'piezas_efectivas_total': 153.8, 'fotos_vistas_%': 100.0, 'max_exposicion_foto': 3, 'acepta': None}; E22_a1: {'piezas_efectivas_total': 154.9, 'fotos_vistas_%': 100.0, 'max_exposicion_foto': 3, 'acepta': False}; E22_a05: {'piezas_efectivas_total': 200.5, 'fotos_vistas_%': 100.0, 'max_exposicion_foto': 8, 'acepta': True}; E22_a0: {'piezas_efectivas_total': 218.5, 'fotos_vistas_%': 98.8, 'max_exposicion_foto': 17, 'acepta': False}
- **Notas:** Diagnóstico del desequilibrio por pieza (train v3.1), reconstrucción exacta del calendario de C_v3 y simulación de 600 act. con muestreo por pieza (alfa 1, 0,5, 0). Sin entrenamiento. · E22 PREPARADO Y APLAZADO (decisión del usuario, 2026-12-02): no se crea ni entrena ningún adaptador E22; calendarios, tablas, gráficas y propuesta conservados. Motivo: el desequilibrio por pieza no explica el fallo de las 4 geométricas.

### 22h · `20261208_225116` — ✅ completado

- **Notebook fuente:** `22h_Analisis_E22_vs_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp22_analisis/20261208_225116/22h_Analisis_E22_vs_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/22h_Analisis_E22_vs_Cv3__20261208_225116.ipynb`
- **Resultados:** `~modelos/resultados/exp22_analisis/20261208_225116`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 15/15 celdas ejecutadas, 15 con salida, 0 errores, 23 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_paso_600_C_v3: 0.16507; val_paso_600_E22: 0.16513; val_dif_rel_%: 0.036; knn_hog_objetivo_C_v3: 25.0; knn_hog_objetivo_E22: 35.0; knn_hog_control_C_v3: 38.0; knn_hog_control_E22: 30.0; corr_geo_geo_C_v3: 0.582; corr_geo_geo_E22: 0.527; diversidad_hog_geo_C_v3: 0.583; diversidad_hog_geo_E22: 0.624; acierto_por_imagen_C_v3: 58.7; acierto_por_imagen_E22: 60.0; sscd_mediana_C_v3: 0.504; sscd_mediana_E22: 0.47; criterios_cumplidos: {'K1 ε-MSE val (orientativo)': True, 'K2 kNN-HOG talin+turan_rua': True, 'K3 % acierto por imagen': True, 'K4 diversidad HOG geo y cuota de pieza dominante': False, 'K5 SSCD (originalidad)': True, 'K6 kNN-HOG clases de control': True}; reproducibilidad_generacion_identicas_%: 100.0; evaluacion_humana: pendiente (plantillas vacías)
- **Notas:** Análisis E22 frente a C_v3 (criterios K1–K6 fijados antes)

### 23 · `20261209_142000_validacion` — ✅ completado

- **Notebook fuente:** `23_Duracion_1200_Actualizaciones.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp23_duracion_1200/20261209_142000_validacion/23_Duracion_1200_Actualizaciones_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/23_Duracion_1200_Actualizaciones__20261209_142000_validacion.ipynb`
- **Resultados:** `~modelos/resultados/exp23_duracion_1200/20261209_142000_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/exp23_duracion_1200/20261209_142000_validacion`
- **Verificación de salidas:** 23/23 celdas ejecutadas, 23 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.168973907828331; paso_mejor: 4; val_paso_600: 0.16923; val_final: 0.16897
- **Notas:** Prueba de integración del nb 23 (4 actualizaciones); no es un resultado

### 23 · `20261209_150000_validacion` — ✅ completado

- **Notebook fuente:** `23_Duracion_1200_Actualizaciones.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp23_duracion_1200/20261209_150000_validacion/23_Duracion_1200_Actualizaciones_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/23_Duracion_1200_Actualizaciones__20261209_150000_validacion.ipynb`
- **Resultados:** `~modelos/resultados/exp23_duracion_1200/20261209_150000_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/exp23_duracion_1200/20261209_150000_validacion`
- **Verificación de salidas:** 23/23 celdas ejecutadas, 23 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.16897380352020264; paso_mejor: 4; val_paso_600: 0.16923; val_final: 0.16897
- **Notas:** Prueba de integración del nb 23 v2 (4 actualizaciones); no es un resultado

### 23 · `20261209_155938` — ✅ completado

- **Notebook fuente:** `23_Duracion_1200_Actualizaciones.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp23_duracion_1200/20261209_155938/23_Duracion_1200_Actualizaciones_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/23_Duracion_1200_Actualizaciones__20261209_155938.ipynb`
- **Resultados:** `~modelos/resultados/exp23_duracion_1200/20261209_155938`
- **Checkpoints / adaptadores:** `~modelos/lora/exp23_duracion_1200/20261209_155938`
- **Verificación de salidas:** 23/23 celdas ejecutadas, 23 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.1644791215658188; paso_mejor: 1200; val_paso_600: 0.16507; val_final: 0.16448
- **Notas:** E23: C_v3 con 1200 actualizaciones desde cero (única variable: duración); autorizado por el usuario 09/12/2026

### 23h · `20261209_150000_prueba` — ✅ completado

- **Notebook fuente:** `23h_Analisis_E23_vs_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp23_analisis/20261209_150000_prueba/23h_Analisis_E23_vs_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/23h_Analisis_E23_vs_Cv3__20261209_150000_prueba.ipynb`
- **Resultados:** `~modelos/resultados/exp23_analisis/20261209_150000_prueba`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 14/14 celdas ejecutadas, 14 con salida, 0 errores, 24 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_C_v3: 0.16507; val_E23_600: 0.16923; val_E23_1200: 0.16897; val_dif_rel_%_principal: 2.362; val_dif_rel_%_ruido: 2.519; knn_hog_geo_C_v3: 25.0; knn_hog_geo_E23_600: 50.0; knn_hog_geo_E23_1200: 50.0; knn_hog_fig_C_v3: 33.3; knn_hog_fig_E23_600: 0.0; knn_hog_fig_E23_1200: 33.3; geometricas_sobre_banda: []; corr_geo_geo_C_v3: 0.518; corr_geo_geo_E23_600: 0.397; corr_geo_geo_E23_1200: 0.403; purpura_%_C_v3: 33.0; purpura_%_E23_600: 3.7; purpura_%_E23_1200: 3.1; acierto_sens_C_v3: 58.7; acierto_sens_E23_600: 50.0; acierto_sens_E23_1200: 50.0; sscd_mediana_C_v3: 0.454; sscd_mediana_E23_600: 0.227; sscd_mediana_E23_1200: 0.21; memorizacion_E23_1200_sobre_umbral: 0; sscd_E23_1200_sobre_tau: 0; reproducibilidad_generacion_identicas_%: 0.0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/)
- **Notas:** Ensayo del 23h con la ejecución de validación del 23 (1 semilla); no es un resultado

### 23h · `20261209_211542` — ✅ completado

- **Notebook fuente:** `23h_Analisis_E23_vs_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp23_analisis/20261209_211542/23h_Analisis_E23_vs_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/23h_Analisis_E23_vs_Cv3__20261209_211542.ipynb`
- **Resultados:** `~modelos/resultados/exp23_analisis/20261209_211542`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 14/14 celdas ejecutadas, 14 con salida, 0 errores, 24 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_C_v3: 0.16507; val_E23_600: 0.16507; val_E23_1200: 0.16448; val_dif_rel_%_principal: -0.361; val_dif_rel_%_ruido: -0.0; knn_hog_geo_C_v3: 25.0; knn_hog_geo_E23_600: 22.5; knn_hog_geo_E23_1200: 42.5; knn_hog_fig_C_v3: 46.7; knn_hog_fig_E23_600: 46.7; knn_hog_fig_E23_1200: 63.3; geometricas_sobre_banda: ['medeng_talin', 'medeng_turan_rua']; corr_geo_geo_C_v3: 0.582; corr_geo_geo_E23_600: 0.581; corr_geo_geo_E23_1200: 0.496; purpura_%_C_v3: 29.3; purpura_%_E23_600: 29.2; purpura_%_E23_1200: 20.9; acierto_sens_C_v3: 58.7; acierto_sens_E23_600: 58.7; acierto_sens_E23_1200: 69.3; sscd_mediana_C_v3: 0.504; sscd_mediana_E23_600: 0.504; sscd_mediana_E23_1200: 0.565; memorizacion_E23_1200_sobre_umbral: 0; sscd_E23_1200_sobre_tau: 0; reproducibilidad_generacion_identicas_%: 100.0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/)
- **Notas:** Análisis de E23 (20261209_155938) frente a C_v3

### 24 · `20261202_225046` — ✅ completado

- **Notebook fuente:** `24_Factibilidad_Img2Img_Plantillas_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/img2img_plantillas/20261202_225046/24_Factibilidad_Img2Img_Plantillas_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/24_Factibilidad_Img2Img_Plantillas_Cv3__20261202_225046.ipynb`
- **Resultados:** `~modelos/resultados/img2img_plantillas/20261202_225046`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 13/13 celdas ejecutadas, 12 con salida, 0 errores, 12 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** C_v3_st25: {'corr_gris_plantilla': 0.993, 'casi_copias': 24, 'purpura_pct': 0.0, 'diversidad': 0.01, 'knn_acierto_pct': 37.5}; C_v3_st45: {'corr_gris_plantilla': 0.977, 'casi_copias': 24, 'purpura_pct': 0.0, 'diversidad': 0.037, 'knn_acierto_pct': 33.3}; C_v3_st65: {'corr_gris_plantilla': 0.886, 'casi_copias': 8, 'purpura_pct': 0.2, 'diversidad': 0.191, 'knn_acierto_pct': 41.7}; C_v3_st80: {'corr_gris_plantilla': 0.587, 'casi_copias': 0, 'purpura_pct': 3.3, 'diversidad': 0.593, 'knn_acierto_pct': 41.7}; C_v3_st90: {'corr_gris_plantilla': 0.318, 'casi_copias': 0, 'purpura_pct': 7.5, 'diversidad': 0.859, 'knn_acierto_pct': 41.7}; libre_C_v3: {'purpura_pct': 38.398, 'chi2_vs_train': 0.642, 'knn_acierto_pct': 25.0, 'diversidad_semillas': 0.987, 'imagenes': 12.0}; purpura_real_geo_pct: 6.1; evaluacion_humana: pendiente (plantilla vacía)
- **Notas:** Factibilidad img2img (generación guiada complementaria) con 8 plantillas sintéticas originales sobre C_v3; strength 0,25/0,45/0,65 (+0,80/0,90 de ampliación); semillas 1000-1002; control base sin LoRA y referencia libre. Solo inferencia.

### 25a · `20261208_200556` — ✅ completado

- **Notebook fuente:** `25a_Auditoria_Transformaciones_Roboflow.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/auditoria_transformaciones_roboflow/20261208_200556/25a_Auditoria_Transformaciones_Roboflow_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/25a_Auditoria_Transformaciones_Roboflow__20261208_200556.ipynb`
- **Resultados:** `~modelos/resultados/auditoria_transformaciones_roboflow/20261208_200556`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 20/20 celdas ejecutadas, 20 con salida, 0 errores, 12 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** pares_train: 723; pares_val: 62; estados_train: {'no_concluyente': 391, 'confirmada': 181, 'ambigua': 151}; estados_val: {'no_concluyente': 33, 'ambigua': 17, 'confirmada': 12}; train_confirmados_90_o_transpos: 0; train_confirmados_vertical_o_180: 4; train_confirmados_volteo_h: 7; train_confirmados_identidad: 170; val_confirmados_no_identidad: 1; tau: 0.576635557413101; tau_reg: 0.576; delta: 0.02; precision_semirreal_COMP: 1.0; fpr_negativos_COMP_%: 0.48; metodo_fiable: True; cota_inf_exposiciones_%_max_geometrica_explicita: 0.0; piezas_contradiccion_explicita: 0; archivos_candidatos_revision: 0; recomienda_revision_dataset: False
- **Notas:** Auditoria de solo lectura de transformaciones Roboflow entre variantes de un mismo grupo_rf; sin entrenamiento; test no leido

### 26 · `20261212_092428_validacion` — ✅ completado

- **Notebook fuente:** `26_LoRA_SDXL_Base.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp26_sdxl_base/20261212_092428_validacion/26_LoRA_SDXL_Base_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/26_LoRA_SDXL_Base__20261212_092428_validacion.ipynb`
- **Resultados:** `~modelos/resultados/exp26_sdxl_base/20261212_092428_validacion`
- **Checkpoints / adaptadores:** `~modelos/lora/exp26_sdxl_base/20261212_092428_validacion`
- **Verificación de salidas:** 23/23 celdas ejecutadas, 23 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.1590309888124466; paso_mejor: 4; modelo_base: stabilityai/stable-diffusion-xl-base-1.0; resolucion: 768; knn_hog_medio_E26: 14.285714285714286; knn_hog_medio_C_v3: None
- **Notas:** Prueba de integración y de memoria del nb 26 (SDXL, 768 px, 4 actualizaciones); no es un resultado

### 26 · `20261212_100726` — ✅ completado

- **Notebook fuente:** `26_LoRA_SDXL_Base.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp26_sdxl_base/20261212_100726/26_LoRA_SDXL_Base_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/26_LoRA_SDXL_Base__20261212_100726.ipynb`
- **Resultados:** `~modelos/resultados/exp26_sdxl_base/20261212_100726`
- **Checkpoints / adaptadores:** `~modelos/lora/exp26_sdxl_base/20261212_100726`
- **Verificación de salidas:** 23/23 celdas ejecutadas, 23 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_mejor: 0.15618933737277985; paso_mejor: 600; modelo_base: stabilityai/stable-diffusion-xl-base-1.0; resolucion: 768; knn_hog_medio_E26: 30.0; knn_hog_medio_C_v3: 37.142857142857146
- **Notas:** E26: LoRA C_v3 sobre SDXL base 1.0 (768 px, 600 actualizaciones); autorizado por el usuario el 12/12/2026

### 26h · `20261212_100652_prueba` — ✅ completado

- **Notebook fuente:** `26h_Analisis_SDXL_vs_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp26_analisis/20261212_100652_prueba/26h_Analisis_SDXL_vs_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/26h_Analisis_SDXL_vs_Cv3__20261212_100652_prueba.ipynb`
- **Resultados:** `~modelos/resultados/exp26_analisis/20261212_100652_prueba`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 14/14 celdas ejecutadas, 14 con salida, 0 errores, 27 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_reduccion_vs_base_%_C_v3: 2.59; val_reduccion_vs_base_%_E26: 0.36; knn_hog_geo_A_DPO: 50.0; knn_hog_geo_C_v3: 25.0; knn_hog_geo_A_SDXL: 25.0; knn_hog_geo_E26: 25.0; knn_hog_fig_A_DPO: 0.0; knn_hog_fig_C_v3: 33.3; knn_hog_fig_A_SDXL: 33.3; knn_hog_fig_E26: 0.0; geometricas_sobre_banda: []; geometricas_bajo_banda: []; corr_geo_geo_A_DPO: 0.331; corr_geo_geo_C_v3: 0.518; corr_geo_geo_A_SDXL: 0.373; corr_geo_geo_E26: 0.304; purpura_%_A_DPO: 5.4; purpura_%_C_v3: 33.0; purpura_%_A_SDXL: 2.0; purpura_%_E26: 2.1; purpura_%_real_train: 4.4; acierto_sens_A_DPO: 34.7; acierto_sens_C_v3: 58.7; acierto_sens_A_SDXL: 35.7; acierto_sens_E26: 50.0; sscd_mediana_A_DPO: 0.266; sscd_mediana_C_v3: 0.454; sscd_mediana_A_SDXL: 0.28; sscd_mediana_E26: 0.276; memorizacion_E26_sobre_umbral: 0; sscd_E26_sobre_tau: 0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/)
- **Notas:** Prueba del 26h con la validación del 26 (1 semilla); no es un resultado

### 26h · `20261212_140712` — ✅ completado

- **Notebook fuente:** `26h_Analisis_SDXL_vs_Cv3.ipynb`
- **Notebook ejecutado (original):** `~modelos/resultados/exp26_analisis/20261212_140712/26h_Analisis_SDXL_vs_Cv3_ejecutado.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/26h_Analisis_SDXL_vs_Cv3__20261212_140712.ipynb`
- **Resultados:** `~modelos/resultados/exp26_analisis/20261212_140712`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 14/14 celdas ejecutadas, 14 con salida, 0 errores, 27 imágenes incrustadas, 0 figuras anexadas
- **Métricas principales:** val_reduccion_vs_base_%_C_v3: 2.59; val_reduccion_vs_base_%_E26: 2.14; knn_hog_geo_A_DPO: 22.5; knn_hog_geo_C_v3: 25.0; knn_hog_geo_A_SDXL: 27.5; knn_hog_geo_E26: 27.5; knn_hog_fig_A_DPO: 23.3; knn_hog_fig_C_v3: 46.7; knn_hog_fig_A_SDXL: 23.3; knn_hog_fig_E26: 36.7; geometricas_sobre_banda: ['sese_weor']; geometricas_bajo_banda: ['medeng_laa_waler', 'medeng_talin']; corr_geo_geo_A_DPO: 0.379; corr_geo_geo_C_v3: 0.582; corr_geo_geo_A_SDXL: 0.303; corr_geo_geo_E26: 0.428; purpura_%_A_DPO: 17.7; purpura_%_C_v3: 29.3; purpura_%_A_SDXL: 3.8; purpura_%_E26: 72.8; purpura_%_real_train: 4.4; acierto_sens_A_DPO: 34.7; acierto_sens_C_v3: 58.7; acierto_sens_A_SDXL: 26.7; acierto_sens_E26: 80.0; sscd_mediana_A_DPO: 0.271; sscd_mediana_C_v3: 0.504; sscd_mediana_A_SDXL: 0.246; sscd_mediana_E26: 0.472; memorizacion_E26_sobre_umbral: 0; sscd_E26_sobre_tau: 0; evaluacion_humana: pendiente (plantilla ciega vacía en evaluacion_ciega/)
- **Notas:** Análisis E26 (SDXL) frente a C_v3

### app_demo · `20261129` — ☑️ completado (sin notebook ejecutado)

- **Notebook fuente:** `app/motiflora_app.py`
- **Notebook ejecutado (original):** `—`
- **Copia en el proyecto:** `—`
- **Resultados:** `~modelos/resultados/demo_app/20261129`
- **Checkpoints / adaptadores:** `~modelos/lora/piloto_prompts_descriptivos/20261127_144344/mejor`
- **Verificación de salidas:** —
- **Métricas principales:** s_por_imagen: 3.5; autocomprobacion: OK
- **Notas:** Aplicación Gradio local; imágenes guardadas desde la app.

### informe_dataset · `20261114_en_proyecto` — ⚠️ incompleto

- **Notebook fuente:** `Visualizaciones_Informe_Motif_Sikka_ROI.ipynb`
- **Notebook ejecutado (original):** `Visualizaciones_Informe_Motif_Sikka_ROI.ipynb`
- **Copia en el proyecto:** `notebooks_ejecutados/Visualizaciones_Informe_Motif_Sikka_ROI__20261114_en_proyecto__INCOMPLETO.ipynb`
- **Resultados:** `resultados_informe_dataset`
- **Checkpoints / adaptadores:** —
- **Verificación de salidas:** 6/11 celdas ejecutadas, 6 con salida, 0 errores, 4 imágenes incrustadas, 0 figuras anexadas
- **Notas:** Notebook de figuras del informe; 6 de 11 celdas ejecutadas.
