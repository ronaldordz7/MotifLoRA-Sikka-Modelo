# Informe integral del proyecto MotifLoRA-Sikka

**Generación de motivos textiles ikat de Sikka con Stable Diffusion 1.5 (Diffusion-DPO) adaptado mediante LoRA, y su integración en la aplicación web Kantu Textiles**

Fecha de redacción: 4 de diciembre de 2026
Rama de trabajo de la aplicación: `integracion-motiflora-cv3`
Modelo vigente: **C_v3** (RUN_ID `20261129_201632`, adaptador `mejor`, paso 600)

---

## Convenciones del documento

- **Rutas.** Para no publicar rutas personales, este informe usa marcadores:
  - `<PROYECTO>` es el repositorio de investigación (notebooks, `REGISTRO_EXPERIMENTOS.md`, `notebooks_ejecutados/`).
  - `<MODELOS>` es la carpeta local de pesos y resultados. Contiene `resultados/`, `lora/`, `sscd/` y `huggingface/`.
  - Un resultado se cita como `resultados/<carpeta>/<RUN_ID>/<archivo>`, relativo a `<MODELOS>`.
- **RUN_ID.** Es la marca temporal `AAAAMMDD_HHMMSS` con la que cada notebook nombra su carpeta de salida. Todas las ejecuciones están listadas en `<PROYECTO>/REGISTRO_EXPERIMENTOS.md`, que se genera desde `<PROYECTO>/notebooks_ejecutados/registro_experimentos.json` (56 ejecuciones, última actualización 2026-12-02 23:00).
- **Tipos de afirmación.** Se distinguen cuatro:
  - **[Medido]**: valor numérico leído de un CSV o JSON de resultados, o del registro.
  - **[Documentado]**: decisión o configuración escrita en el notebook o en su `config.json`.
  - **[Observación visual exploratoria]**: revisión de mosaicos hecha por un único revisor, no ciego. No es una evaluación humana válida.
  - **[Interpretación]**: lectura posterior de los resultados, hecha para este informe.
- **Sin evidencia.** Cuando no hay archivo que respalde un dato, se dice expresamente: «sin evidencia registrada».
- **Valores no calculados.** No se inventa ningún valor. Las métricas que no se calcularon aparecen en la sección 12 como pendientes.

---

## 1. Resumen ejecutivo

MotifLoRA-Sikka es un proyecto académico que adapta un modelo generador de imágenes ya existente para producir **motivos textiles inspirados en el ikat de Sikka** (isla de Flores, Indonesia), siete categorías en total:
- **figurativas**: aves (*burung*), figuras humanas (*manu ata bian*) y ciervos (*ruha*);
- **geométricas**: *medeng laa waler*, *medeng talin*, *medeng turan rua* y *sese weor*.

No se entrenó un generador desde cero. Se partió de **Stable Diffusion 1.5**, en su variante ajustada con preferencias humanas (**Diffusion-DPO**), y se le añadió un módulo pequeño de aprendizaje, **LoRA**, que modifica el 0,185 % de los parámetros de la red principal (1 594 368 de 861 115 332). El modelo final, **C_v3**, se entrenó en una GPU portátil de 8 GB en unos 33 minutos y genera una imagen de 512 × 512 en unos 3–4 segundos.

**Qué se logró, con evidencia**
- **El modelo responde a la categoría pedida.** Con descripciones textuales de cada motivo, el modelo distingue mucho mejor qué categoría se le pide que el modelo base.
  - En la validación más limpia disponible (v3.1, 75 fotos de 22 piezas físicas), la métrica de sensibilidad al condicionamiento pasa del 34,7 % del modelo base al 58,7 % de C_v3. Si fuera azar, sería 14,3 %.
- **Las categorías figurativas son las que mejor salen.** En la revisión exploratoria de mosaicos los ciervos y las figuras humanas son reconocibles en casi todas las muestras; las aves, en aproximadamente la mitad.
- **No se detectó memorización.** Con un detector de copias calibrado (SSCD, sección 9), ninguna de las imágenes analizadas está por encima del umbral de copia, mientras que el detector sí encontró el 97–100 % de las copias de control conocidas. Este análisis se hizo con el modelo C, la versión anterior a C_v3; para C_v3 solo hay un control más simple, que también dio 0 casos.
- **El modelo se integró en Kantu Textiles**, con una API FastAPI versionada que:
  - ofrece generación libre y guiada por plantilla;
  - reproduce exactamente las imágenes de referencia;
  - se demostró temporalmente desde el frontend publicado en Vercel a través de un túnel. El túnel ya está cerrado.

**Qué no se logró o sigue abierto**
- **Las categorías geométricas no reproducen bien su estructura.** El modelo tiende a una celosía genérica, parecida entre categorías, y a un sesgo de color púrpura: 32–38 % de píxeles púrpura en las generadas frente a un 4–6 % en las fotos reales.
  - Dos intentos de corregirlo con texto (prompts estructurales, experimento 20; captions detalladas, experimento 21) no lo resolvieron.
  - La alternativa que sí funcionó en las pruebas es la **generación guiada por plantilla** (img2img, experimento 24). La estructura la pone una plantilla sintética y el modelo la convierte en textura textil; con strength 0,80, en la revisión exploratoria la estructura se mantiene en 5 de 6 casos para *turan rua* y *sese weor*, y en 6 de 6 para *talin*.
- **Problemas de los datos de validación.** La auditoría de datos (experimentos 13–18) mostró que:
  - el conjunto de prueba histórico compartía piezas físicas con entrenamiento: 46 de 100 fotos eran la misma tela fotografiada otra vez;
  - por eso los resultados del notebook 11 **no son una evaluación independiente**;
  - la validación corregida (v3.1) es pequeña: 22 piezas, y una sola pieza en *talin*.
- **No hay evaluación humana ciega.** Las plantillas preparadas (70, 140 y 240 imágenes) están vacías.
- **No se calcularon** FID, KID, CLIPScore, LPIPS ni medidas de precisión/recall/F1 sobre un clasificador independiente.

**Conclusión breve.** El proyecto demuestra que una adaptación LoRA ligera de SD 1.5 puede aprender, en hardware modesto, el vocabulario visual de motivos ikat figurativos, sin copiar las fotos de entrenamiento. Las estructuras geométricas requieren una guía explícita, que hoy da la plantilla en img2img. Las métricas cuantitativas son automáticas y aproximadas; la calidad percibida por personas todavía no se ha medido.

---

## 2. Contexto y planteamiento del problema

### 2.1 Contexto

El tejido ikat de la regencia de Sikka (Flores Oriental, Indonesia) usa motivos con nombre propio: aves, ciervos, figuras humanas y composiciones geométricas de rombos, medallones y ganchos. El proyecto usa el conjunto público **Motif-Sikka-ROI v2** (Reja, Rokhman y Sihabuddin, 2026, Mendeley Data, doi:10.17632/rbsg4gwp6d.2, licencia CC BY 4.0). Es un conjunto de recortes (*regions of interest*) de fotografías de telas.

El notebook de exploración (`00_Exploracion_Motif_Sikka_ROI.ipynb`) advierte que los diseños son **indonesios, no peruanos**. Esto importa, porque la aplicación de destino, Kantu Textiles, tiene identidad andina. La aplicación usa los motivos de Sikka como **demostración técnica** del flujo de generación, no como representación de un patrimonio textil peruano.

### 2.2 Problema

Generar imágenes nuevas, coherentes con cada categoría de motivo, que:
1. se parezcan visualmente a un textil ikat;
2. respeten los rasgos de la categoría pedida;
3. no sean copias de las fotos de entrenamiento;
4. se puedan producir en una GPU de consumo (RTX 5060 Laptop, 8 GB).

### 2.3 Objetivos originales frente a resultados obtenidos

| Objetivo original (documentado) | Qué ocurrió | Estado |
|---|---|---|
| Entrenar un DDPM con una U-Net ligera a 64 × 64 (plan inicial de nb 00/01) | Se descartó en nb 02 en favor de afinar SD 1.5 con LoRA: un DDPM desde cero con unas 1000 fotos daría baja resolución y baja calidad | **Reemplazado** [Documentado] |
| Usar las 24 clases del conjunto | Se eligieron 7 por diversidad visual y número de orígenes independientes (nb 04) | **Acotado** |
| Condicionar por nombre de categoría | CLIP no entiende nombres como «medeng talin». Se cambió a descripciones visuales (nb 06–07) | **Reformulado** |
| Medir la fidelidad en un test independiente | El test histórico resultó contaminado (46/100 fotos de piezas presentes en train). Se rehízo la partición por pieza física (v3.1) | **Parcial**: validación limpia pero pequeña |
| Generar estructuras geométricas fieles solo con texto | No se logró (nb 19, 20, 21) | **No alcanzado**; alternativa img2img (nb 24) |
| Demostrar ausencia de memorización | Sin copias detectadas con SSCD calibrado (nb 14) sobre el modelo C | **Logrado para C**; para C_v3, control simplificado |
| Integrar el modelo en una aplicación web | API FastAPI v1 + frontend Vercel; demo temporal por túnel | **Logrado (prototipo, no producción)** |
| Evaluación humana | Plantillas preparadas, sin rellenar | **Pendiente** |

---

## 3. Fundamentos teóricos

Esta sección explica los conceptos necesarios para entender las decisiones y las métricas. Los ejemplos son del propio proyecto.

### 3.1 IA generativa

Un modelo generativo aprende la distribución de un conjunto de datos para producir muestras nuevas que parezcan de esa misma distribución. Un clasificador responde «¿esto es un ciervo?»; un modelo generativo responde «dibuja algo que parezca un *ruha*». El reto doble del proyecto es la **fidelidad** (que parezca un *ruha* de Sikka) y la **novedad** (que no sea una foto del conjunto con ruido).

### 3.2 Modelos de difusión

Un modelo de difusión aprende a **quitar ruido**. En entrenamiento se toma una imagen, se le añade ruido gaussiano en una cantidad indicada por un paso temporal *t* (de 0 a 1000) y se entrena una red para predecir el ruido añadido (ε). La pérdida es el error cuadrático medio entre el ruido real y el predicho: la **ε-MSE**, que el proyecto usa como pérdida de validación.

Para generar se hace el camino inverso: se parte de ruido puro y la red lo elimina poco a poco hasta que queda una imagen. Con 1000 pasos sería lento; los *schedulers* modernos, como **DPM-Solver++** (DPMSolverMultistep), que es el usado aquí, consiguen buenas imágenes en unos 20–30 pasos. El proyecto usa 30.

*Ejemplo:* con *t* = 900 la imagen de un *medeng turan rua* casi no se ve. Con *t* = 100 se ve el rombo central y apenas un poco de grano. La red aprende a predecir el ruido en ambos extremos.

### 3.3 Stable Diffusion 1.5 y difusión latente

Difundir directamente sobre 512 × 512 × 3 píxeles es caro. **Stable Diffusion** trabaja en un **espacio latente** comprimido. Tiene tres piezas:

- **VAE (autocodificador variacional).** Comprime la imagen de 512 × 512 × 3 a un latente de 64 × 64 × 4 (factor 8 por lado) y la reconstruye al final. Como la compresión tiene pérdida, el VAE pone un techo a la nitidez de los detalles finos.
  - El nb 09 midió una **PSNR de 24,4–34,0 dB** al reconstruir fotos de Sikka.
  - Las tramas muy finas, como la celosía de *talin*, son las que más sufren.
- **U-Net.** Es la red que predice el ruido en el espacio latente: tiene un codificador y un decodificador con conexiones de salto, y bloques de atención. Es la parte que se adapta en este proyecto (861 M de parámetros).
- **Codificador de texto CLIP (ViT-L/14).** Convierte el prompt en 77 vectores de 768 dimensiones. La U-Net los consulta mediante **atención cruzada**: las capas `attn2`, con proyecciones `to_q`, `to_k`, `to_v` y `to_out`.

### 3.4 Diffusion-DPO

**DPO (Direct Preference Optimization)** ajusta un modelo con pares de imágenes «preferida / rechazada» según juicios humanos, sin entrenar un modelo de recompensa aparte. El proyecto usa la U-Net `mhdang/dpo-sd1.5-text2image-v1` (revisión `66867e7`), que es SD 1.5 ajustado con Diffusion-DPO (Wallace et al., 2024), junto con el VAE y CLIP de SD 1.5 (revisión `451f4fe`).

**Decisión documentada (nb 02):** partir de una base que ya sigue mejor los prompts y tiene mejor calidad estética, para gastar el escaso presupuesto de entrenamiento en el estilo Sikka y no en la calidad general.

**Interpretación:** el nb 06 mostró que el modelo base, sin LoRA, ya alcanza un 16,8 % de sensibilidad con nombres de categoría, prácticamente el azar. La ventaja de DPO no evita el problema de que CLIP no conoce el vocabulario sikka.

### 3.5 LoRA frente a QLoRA

**LoRA (Low-Rank Adaptation, Hu et al., 2021)** congela los pesos originales *W* y aprende una corrección de bajo rango: *W' = W + (α/r)·B·A*, donde *A* mide *r × d* y *B* mide *d × r*, con *r* pequeño. Aquí:
- *r* = 8 y α = 8;
- se aplica solo a las proyecciones de atención `to_q`, `to_k`, `to_v` y `to_out.0`;
- son 256 tensores LoRA y 1 594 368 parámetros entrenables (0,1852 % de la U-Net) [Medido, `resultados/linea_base_c_v3/20261129_201632/config.json`];
- el adaptador ocupa unos 6,4 MB.

**QLoRA (Dettmers et al., 2023)** añade a LoRA la **cuantización a 4 bits** del modelo base congelado. Está pensado sobre todo para modelos de lenguaje grandes que no caben en la GPU. **Este proyecto no usa QLoRA:**
- la U-Net base se carga congelada en fp16;
- el LoRA se entrena en fp32 con precisión mixta (autocast + GradScaler);
- con *gradient checkpointing* el pico de memoria fue de unos 3,1 GiB, así que no hacía falta cuantizar.

Cuantizar a 4 bits una U-Net de difusión además suele degradar la calidad visual. No se probó.

### 3.6 Prompt y condicionamiento

El **prompt** es el texto que condiciona la generación. El nb 06 descubrió que CLIP no reconoce los nombres sikka: «a traditional Sikka ikat textile motif, *medeng talin* pattern» y «… *ruha* pattern» producían imágenes casi iguales con la misma semilla (correlación de 0,82 entre categorías). La solución, en los nb 06–07, fue escribir **descripciones visuales** que CLIP sí entiende.

Prompts vigentes de C_v3 [Documentado, `lora/linea_base_c_v3/20261129_201632/mejor/prompts.json`]. Todos usan la plantilla «a traditional Sikka ikat textile motif, {descripción}, flat graphic design»:

| Categoría | Descripción |
|---|---|
| burung | large stylized birds with long tails perched among leafy branches and flowers |
| manu_ata_bian | rows of tall standing stylized human figures with raised arms |
| medeng_laa_waler | vertical columns of large oval medallions filled with small geometric ornaments |
| medeng_talin | dense diamond lattice of thin lines enclosing small cross-shaped flowers |
| medeng_turan_rua | one large central diamond medallion filled with hooked floral ornaments, symmetric |
| ruha | stylized deer with branching antlers standing among flowers and leafy branches |
| sese_weor | large angular figures with radiating star shapes, hooks and S-shaped spirals |

El prompt negativo es la cadena vacía.

### 3.7 Guía libre de clasificador (CFG)

En cada paso la U-Net predice el ruido dos veces, con prompt (ε_c) y sin prompt (ε_u), y combina: *ε = ε_u + s·(ε_c − ε_u)*. Con *s* = 1 no hay refuerzo; los valores altos siguen más el prompt, a costa de saturación y menor diversidad.
- El proyecto valida *s* = 7,5, el valor estándar de SD 1.5.
- En la app, otros valores llevan la marca «parámetros no validados experimentalmente».

### 3.8 Pasos de inferencia y semillas

- **Pasos:** cuántas iteraciones de eliminación de ruido hace el *scheduler*. Se validaron 30.
- **Semilla:** fija el ruido inicial. Con la misma semilla, el mismo prompt y los mismos parámetros, la imagen es la misma.
  - El proyecto genera el ruido en la **CPU** con un `torch.Generator` sembrado. Así no depende de la GPU y es reproducible.
  - La integración en Kantu reprodujo las referencias de los notebooks con diferencia de 0,00 en lote y de 0,14–1,4/255 de media en imágenes sueltas (sección 6.33).

*Hallazgo relevante (nb 20):* la semilla domina la composición. Con la misma semilla, categorías geométricas distintas comparten disposición global. Por eso la correlación entre categorías con la misma semilla se usa como síntoma de que el modelo no diferencia estructuras.

### 3.9 txt2img, img2img y strength

- **txt2img (modalidad «libre»):** se parte de ruido puro y la estructura sale únicamente del prompt y la semilla.
- **img2img (modalidad «guiada», SDEdit, Meng et al., 2022):**
  1. se codifica una imagen guía con el VAE;
  2. se le añade ruido hasta un paso intermedio;
  3. desde ahí se elimina el ruido con el prompt.
- **strength (s)** fija hasta dónde se añade ruido. Con 30 pasos se ejecutan los últimos ⌊30·s⌋:
  - s = 0,25 → 7 pasos: casi una copia de la plantilla;
  - s = 0,80 → 24 pasos: se conserva la estructura gruesa y se reinventa la textura;
  - s = 0,90 → 27 pasos: la plantilla casi se pierde.

*Ejemplo:* una plantilla en gris con un rombo central y bordes de ganchos, con strength 0,80 y el prompt de *turan rua*, da una imagen con aspecto de tejido que mantiene el rombo central (nb 24).

### 3.10 Fine-tuning, sobreajuste, memorización y generalización

- **Ajuste fino (fine-tuning):** continuar entrenando un modelo preentrenado con datos propios. Con LoRA se ajustan pocos parámetros, y eso reduce el riesgo de olvidar lo que el modelo ya sabía.
- **Sobreajuste:** el modelo se ajusta tanto a los datos de entrenamiento que empeora en datos nuevos. Su señal típica es que la pérdida de validación deje de bajar mientras la de entrenamiento sigue bajando.
  - En C_v3 la ε-MSE de validación bajó de forma monótona hasta el paso 600, con una brecha de unos 0,003 respecto a train. No hay señal de sobreajuste en esta métrica.
- **Memorización:** un modelo generativo que reproduce (casi) literalmente ejemplos de entrenamiento. Se ha documentado en modelos de difusión entrenados con datos duplicados (Carlini et al., 2023; Somepalli et al., 2023). El riesgo crece con conjuntos pequeños y fotos repetidas, que es justo el caso de este proyecto: 1149 filas duplicadas exactas en el conjunto original y la misma tela fotografiada varias veces.
- **Generalización:** producir variaciones plausibles que no están en los datos, por ejemplo un ciervo en una disposición que no aparece en ninguna foto.

La sección 9 explica cómo se comprobó la memorización.

---

## 4. Conjunto de datos

### 4.1 Origen y características

| Atributo | Valor | Fuente |
|---|---|---|
| Conjunto | Motif-Sikka-ROI v2, subcarpeta `baseline-180 seimbang` (180 por clase, «equilibrado») | nb 00/01 |
| Autores, licencia | Reja, Rokhman y Sihabuddin (2026), Mendeley Data, doi:10.17632/rbsg4gwp6d.2, CC BY 4.0 | ficha del conjunto |
| Clases declaradas | 24 clases × 180 = 4320 PNG | ficha del conjunto |
| Resolución | La ficha declara **224 × 224**. Los notebooks leen recortes de **244 × 244** | **Inconsistencia** (sección 15) |
| Duplicados exactos | 1149 filas duplicadas (mismo SHA) → 3711 imágenes únicas | `<PROYECTO>/resultados_exploracion_sikka/duplicados_exactos.csv` |

El tamaño «equilibrado» de 180 por clase se consiguió en parte **repitiendo** imágenes y con variantes de una misma foto (*augmentation* hecha por los autores), por eso hay tantos duplicados.

### 4.2 Las siete categorías elegidas

| Categoría | Tipo | Imágenes únicas | Orígenes estimados | Rasgo esperado |
|---|---|---|---|---|
| burung | figurativa | 149 | 63 | aves de cola larga posadas entre ramas y flores |
| manu_ata_bian | figurativa | 159 | 78 | filas de figuras humanas con brazos alzados |
| ruha | figurativa | 158 | 60 | ciervos con astas entre flores |
| medeng_laa_waler | geométrica | 152 | 61 | columnas verticales de medallones ovalados |
| medeng_talin | geométrica | 161 | 64 | retícula densa de rombos con flores cruciformes |
| medeng_turan_rua | geométrica | 163 | 66–67 | un gran rombo central con bordes de ganchos |
| sese_weor | geométrica | 152 | 66 | figuras angulares, estrellas, ganchos y espirales en S |

*Fuente:* `<PROYECTO>/resultados_exploracion_sikka/` y `resultados_preparacion_sikka/`. Los «orígenes» se estimaron en nb 01 agrupando variantes de la misma foto.

**Criterio de selección (nb 04).** Se calculó una puntuación automática de diversidad visual por clase y se eligieron las 7 primeras: talin 84,4; turan_rua 69,4; sese_weor 64,9; laa_waler 64,2; burung 63,5; manu_ata_bian 63,2; ruha 62,8. Se descartó koja_wulet (61,5). Después se excluyeron 5 imágenes más tras revisión visual, y así nació el manifiesto v2 (SHA `6bcb3588…766908f`).
*Fuente:* `<PROYECTO>/resultados_seleccion_augmentation/20261118_134028/` (`tabla_categorias.csv`, `resumen_fase04.json`, `decision_clases_v2.json`).

### 4.3 Preprocesado y aumento de datos (augmentation)

Configuración documentada para el entrenamiento (nb 04, 05, 07 y 19):
1. Rotación de ±5°, con recorte del cuadrado inscrito para que no aparezcan esquinas negras.
2. `RandomResizedCrop(512, scale = 0,8–1,0, ratio = 0,95–1,05)`, interpolación bicúbica.
3. `ColorJitter(brillo 0,15, contraste 0,15, saturación 0,05, tono 0)` con probabilidad 0,8. El tono no se altera, para no falsear los colores del tinte.
4. **Sin volteo horizontal** en ninguna de las 7 clases: la decisión dependía de una medida de simetría con umbral 0,5 y ninguna clase lo superó.
5. Latentes: en train se toma una muestra `latent_dist.sample()` del VAE sobre cada imagen aumentada; en validación, la media `latent_dist.mean`.

**Diagnóstico posterior (nb 09).**
- Con estas operaciones el modelo siempre ve la **parte central**, el 64,3 % del lado de cada recorte. Los bordes casi no se ven.
- Se probó si un aumento alternativo con relleno (ALT_ROT_PAD, que añade un 14,8 % de borde) cambiaría la estructura. La diferencia entre objetivo y control fue −0,005, con IC del 95 % [−0,0101; −0,0002]: insignificante en la práctica.
- **Decisión:** no ejecutar el nb 10 (reentrenar con otro *augmentation*) y mantener C.

### 4.4 Duplicados y el concepto de pieza física independiente

Un mismo **tejido físico** (una «pieza») aparece en el conjunto en varias fotos: tomas distintas, recortes de zonas distintas, variantes con brillo o rotación. Si dos fotos de la misma tela caen una en train y otra en validación, el modelo es «evaluado» con algo que en la práctica ya vio. A eso se le llama **fuga de datos** (*leakage*).

El proyecto construyó tres niveles de agrupación, cada vez más estrictos:

| Nivel | Definición | Dónde |
|---|---|---|
| SHA exacto | mismo archivo byte a byte | nb 00/01 |
| `grupo_rf` | unión de imágenes que comparten el hash de origen de Roboflow (unión-búsqueda sobre el nombre) | nb 01/04 |
| **Pieza física (PZ####)** | componentes conexos de un grafo de pares con evidencia visual: SSCD, NCC alineada, hashes, revisión manual. Los niveles de evidencia E0–E3 van de «sin relación» a «revisión obligatoria» | nb 15–18 |

El nb 15 encontró 1614 pares con evidencia y 378 componentes automáticos (hasta 12 fotos en un componente). El nb 15b los consolidó en **296 piezas** agrupadas en **274 bloques**. La regla E2 tuvo un 94 % de precisión en una muestra revisada.

### 4.5 Particiones: inicial, auditoría y corrección

**Partición inicial (v2, nb 04).** Se hizo por `grupo_rf`, con proporción 80/10/10 y semilla 42.

| Clase | train | val | test |
|---|---|---|---|
| burung | 119 | 16 | 14 |
| manu_ata_bian | 130 | 8 | 10 |
| medeng_laa_waler | 119 | 15 | 16 |
| medeng_talin | 128 | 18 | 14 |
| medeng_turan_rua | 128 | 11 | 17 |
| ruha | 128 | 13 | 16 |
| sese_weor | 122 | 14 | 13 |
| **Total** | **874** (336 grupos) | **95** (38 grupos) | **100** (44 grupos) |

**Por qué fallaba.** `grupo_rf` solo une fotos con el mismo origen en Roboflow. Dos fotos distintas de la misma tela, subidas por separado, tienen orígenes distintos y quedaban separadas. La auditoría mostró:
- **nb 13b:** 114 de 874 fotos de train y 14 de 95 de val tienen una pareja con NCC alineada ≥ 0,8.
- **nb 14 (SSCD):** 473 pares candidatos train–train y 93 pares val–train (28 fotos de val). En la revisión visual, 15 fotos de val eran **la misma pieza** que alguna de train, 11 eran dudosas y 2 solo tenían un motivo similar.
- **nb 15b:** contaminación confirmada (entre paréntesis, contando las dudosas):

| Pareja de particiones | Confirmadas | Con dudosas |
|---|---|---|
| val–train | 26 | 41 |
| **test histórico–train** | **46** | 55 |
| val–test | 2 | 16 |

**Por qué partir fotos al azar provoca fugas.** Si una tela tiene 8 fotos y se reparten al azar con 80/10/10, la probabilidad de que todas caigan en la misma partición es 0,8⁸ + 0,1⁸ + 0,1⁸ ≈ 17 %. En el 83 % restante de los casos esa tela está a la vez en train y en evaluación.
- Una métrica medida así premia **recordar** la tela, no **generalizar** el motivo.
- En generación el efecto es doble: infla la sensibilidad y la similitud con val, y hace que «val se parece a train» deje de servir como referencia de memorización.

**Por qué el test histórico ya no es una evaluación independiente.**
1. 46 de sus 100 fotos (55 con dudosas) son piezas presentes en train.
2. Ya se usó una vez, en el nb 11, para elegir y comunicar resultados. El protocolo quedó congelado (`resultados/evaluacion_final/20261129_143300/protocolo_congelado.json`, SHA `9f7263f0…`).
3. En v3.1 sus fotos se trataron como «reservadas» (185 imágenes).

Por tanto, **los números del nb 11 se presentan en este informe como históricos y no como validación limpia.**

### 4.6 Construcción de v3.1 (partición vigente)

1. **nb 16 (v3 «definitiva»):** train 730 / 211 piezas, val 149 / 41 piezas, 185 reservadas y 5 en cuarentena (PZ0118, conflicto de etiqueta). La revisión pieza a pieza la declaró **NO APTA**: 11 piezas de val eran la misma tela que alguna de train, 14 eran dudosas y solo 16 estaban limpias.
2. **nb 17 (dos rondas):** material de revisión y 25 traspasos propuestos, con 40 y 27 candidatas.
3. **nb 18 (v3.1, RUN_ID `20261129_195108`):** 30 piezas traspasadas a train y 11 piezas nuevas en val.
   - Por decisión del usuario, PZ0026, PZ0167, PZ0079 y PZ0240 pasaron a train.
   - El nb 18b (revisión de 6 piezas a 244 px) llevó PZ0273 y PZ0063 a train.
   - Tres ejecuciones fallidas previas: AssertionError, PZ0210 y un CSV mal delimitado.

Distribución final v3.1 [Medido, `resultados/manifiesto_v3_1/20261129_195108/manifiesto_piloto_v3_1.csv`]:

| Clase | train: imágenes / piezas | val: imágenes / piezas |
|---|---|---|
| burung | 120 / 41 | 5 / 2 |
| manu_ata_bian | 110 / 25 | 13 / 3 |
| medeng_laa_waler | 112 / 37 | 16 / 5 |
| medeng_talin | 129 / 24 | **8 / 1** |
| medeng_turan_rua | 99 / 28 | 13 / 4 |
| ruha | 118 / 35 | 8 / 3 |
| sese_weor | 116 / 40 | 12 / 4 |
| **Total** | **804 / 230** | **75 / 22** |

Además hay 185 imágenes reservadas (el test histórico y sus parejas), que no se usan, y 5 en cuarentena. El propio registro marca v3.1 como **de uso exploratorio**.

### 4.7 Límites del tamaño muestral

- **22 piezas de validación** dan intervalos de confianza amplios. Una diferencia de 4 puntos, como 58,7 % frente a 54,7 % entre C_v3 y E21, equivale a 3 fotos de 75 y no es distinguible del ruido.
- ***talin* tiene una sola pieza de validación.** Su número de validación describe una tela, no una categoría.
- **Concentración en train:** la pieza PZ0133 es el 20,2 % de las fotos de *talin* (nb 21a). Las «piezas efectivas» de C_v3 (1/Σ cuota²) son 153,8 sobre 230; en *talin*, 12,2 sobre 24 (nb 22a).
- **Pocas muestras generadas:** 10 imágenes por categoría y modelo en las métricas de imagen dan unos ±15 puntos de incertidumbre por categoría, según advierte el propio nb 11.

---

## 5. Arquitectura y configuración

### 5.1 Componentes

| Componente | Identificador | Revisión | Estado |
|---|---|---|---|
| Base SD 1.5 (VAE, CLIP, tokenizer, scheduler) | `stable-diffusion-v1-5/stable-diffusion-v1-5` | `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` | congelado, fp16 |
| U-Net Diffusion-DPO | `mhdang/dpo-sd1.5-text2image-v1` | `66867e753736784565604ee38829e5039c8b85e7` | congelada, fp16 |
| Adaptador LoRA C_v3 | `lora/linea_base_c_v3/20261129_201632/mejor/` (`lora_peft.safetensors`, `lora_config.json`, `prompts.json`) | paso 600 | entrenado, fp32 |

### 5.2 Hiperparámetros de entrenamiento de C_v3

[Documentado, `resultados/linea_base_c_v3/20261129_201632/config.json`]

| Parámetro | Valor |
|---|---|
| Resolución | 512 |
| LoRA | r = 8, α = 8, inicialización gaussiana, módulos `to_q`, `to_k`, `to_v`, `to_out.0` |
| Inicio | LoRA nuevo desde la U-Net DPO; no continúa ningún adaptador previo |
| Lote | 1 × acumulación de gradiente 4 (lote efectivo 4) |
| Actualizaciones del optimizador | 600 (2 épocas completas; 2400 micro-pasos) |
| Optimizador | AdamW, lr 1·10⁻⁴ constante, weight decay 1·10⁻², max_grad_norm 1,0 |
| Precisión | U-Net base fp16 congelada, LoRA fp32, autocast + GradScaler |
| Memoria | gradient checkpointing; embeddings de CLIP precalculados y CLIP liberado |
| Validación | cada 50 actualizaciones; ε-MSE determinista en *t* ∈ {100, 300, 500, 700, 900} con ruido fijo |
| Checkpoints | cada 100; se elige el de **menor ε-MSE de validación** (val, nunca test) → paso 600 |
| Sensibilidad | *t* ∈ {200, 400, 600, 800} × 2 ruidos, semilla de ruido 142 |
| Muestras | semillas 1000–1009, 30 pasos, CFG 7,5, DPMSolverMultistep |
| Semilla global | 42 |
| Entorno | Python 3.12.3, torch 2.10.0+cu128, CUDA 12.8, diffusers 0.43.0, transformers 5.23.0, peft 0.21.3, RTX 5060 Laptop (7,96 GiB de VRAM), 7,62 GiB de RAM |

**Verificación del condicionamiento** [Medido, `resumen.json`]. Antes de entrenar se comprobó, clase por clase, que:
- el prompt correcto llega a las 2 llamadas `attn2` de prueba;
- 128 de los 256 tensores LoRA reciben gradiente;
- el gradiente con el prompt de otra clase difiere entre un 31 % y un 76 % en relación con el original.

Es decir, el texto sí influye en el aprendizaje.

### 5.3 Inferencia validada

| Parámetro | Valor |
|---|---|
| Scheduler | DPMSolverMultistep (DPM-Solver++), configuración de SD 1.5, nuevo en cada petición |
| Pasos | 30 |
| CFG | 7,5 |
| Prompt negativo | cadena vacía |
| Ruido | generado en CPU con `torch.Generator(seed)` |
| Resolución | 512 × 512 |
| Guiada (img2img) | strength 0,80 validado (rango exploratorio 0,70–0,85); latente de la plantilla = `latent_dist.mean × factor de escala` + `add_noise` con el ruido de la semilla en el *timestep* inicial |

### 5.4 Decisiones documentadas e interpretaciones posteriores

| Decisión | Justificación documentada | Interpretación posterior (para este informe) |
|---|---|---|
| SD 1.5 + LoRA en lugar de DDPM propio | Calidad a 512 px con unas 800 fotos y 8 GB (nb 02) | Sigue siendo correcta: el cuello de botella resultó ser el condicionamiento, no la capacidad |
| U-Net DPO | Mejor adherencia al prompt (nb 02) | No hay comparación directa contra SD 1.5 sin DPO; ventaja no medida |
| 512 px | Comparación 256 vs 512 en nb 03: 512 no fue más lento (1,27 frente a 1,61 s por actualización) y usó 1,93 GiB de VRAM | Viable; el VAE limita igualmente los detalles finos |
| r = 8 en atención | Presupuesto y estabilidad (nb 05) | No se hizo un barrido de rango |
| Descripciones en lugar de nombres | nb 06: los nombres no condicionan | Fue el mayor salto de sensibilidad del proyecto |
| Tokens aprendibles (D) | No sustituyó a C (nb 08): +2 pt de sensibilidad dentro del IC y mismo kNN-HOG | La mejora en sensibilidad no se tradujo en imágenes más fieles |
| 600 actualizaciones | Monotonía de val hasta 600 en C (nb 07) | No se exploró más allá en C_v3; E23 (1200) quedó como propuesta |
| Selección por ε-MSE | Métrica estable y barata | La ε-MSE apenas varía (−2,6 %) y no predice la fidelidad estructural (sección 8) |


---

## 6. Historia cronológica de los experimentos

### 6.0 Inventario

El registro (`<PROYECTO>/REGISTRO_EXPERIMENTOS.md`) contiene **56 ejecuciones**. Incluye repeticiones, ejecuciones de validación y fallidas. En este informe se agrupan en **32 etapas ejecutadas**, más la integración en Kantu Textiles, que no figura en el registro de notebooks. Hay además **3 etapas que no se ejecutaron**:

| Etapa | Estado | Motivo |
|---|---|---|
| nb 10 (reentrenar con otro *augmentation*) | **No ejecutada** por decisión | El nb 09 mostró un efecto insignificante |
| nb 12 | **No existe** en el repositorio | Sin evidencia |
| E22 (muestreo por pieza) | **Preparado y aplazado**: calendarios generados, sin entrenamiento | Decisión del 2026-12-02 |
| E23 (1200 actualizaciones desde cero) | **Solo propuesta** | Probabilidad de éxito estimada baja o moderada |

Las etapas 00 e `informe_dataset` constan como **incompletas** en el registro (2/9 y 6/11 celdas ejecutadas).

Cada etapa se describe con la misma estructura:
- objetivo;
- hipótesis;
- problema;
- configuración y datos;
- cambios;
- métricas y resultados;
- observaciones visuales;
- errores;
- limitaciones;
- conclusión y decisión;
- evidencia.

Si un campo no aplica, se indica.

---

### 6.1 nb 00: exploración del conjunto Motif-Sikka-ROI (INCOMPLETO)
- **Objetivo:** conocer clases, tamaños y duplicados.
- **Hipótesis:** no aplica (exploración).
- **Problema:** el conjunto «equilibrado» podía contener repeticiones.
- **Configuración y datos:** 24 clases × 180.
- **Resultados [Medido]:**
  - 1149 filas duplicadas exactas;
  - 3711 imágenes únicas;
  - orígenes estimados por clase (sección 4.2).
- **Errores:** el notebook quedó con 2 de 9 celdas ejecutadas y 2 errores.
- **Limitaciones:** los resultados que sirvieron después proceden sobre todo del nb 01.
- **Conclusión:** existe una duplicación considerable, que obliga a agrupar antes de particionar.
- **Evidencia:** `00_Exploracion_Motif_Sikka_ROI.ipynb`, `<PROYECTO>/resultados_exploracion_sikka/`.

### 6.2 nb 01: preparación del conjunto
- **Objetivo:** depurar el conjunto y hacer una primera partición sin fugas evidentes.
- **Plan original documentado:** DDPM con U-Net ligera a 64 × 64.
- **Configuración:**
  - eliminación de duplicados por SHA;
  - grupos de origen;
  - 80/10/10 por grupo, semilla 42.
- **Resultados:** tablas de clases originales y depuradas, y distribución por partición y por grupo.
- **Limitaciones:** el agrupamiento por origen no detecta la misma tela subida por separado. Se descubrió en los nb 13–15.
- **Decisión:** usar esta partición como base del nb 04.
- **Evidencia:** `01_Preparacion_Dataset.ipynb`, `<PROYECTO>/resultados_preparacion_sikka/`.

### 6.3 nb 02: prueba de humo de LoRA (smoke test)
- **Objetivo:** comprobar si es viable entrenar LoRA sobre SD 1.5 DPO en la GPU de 8 GB.
- **Hipótesis:** cabe en memoria y la pérdida baja.
- **Cambio de rumbo [Documentado]:** se abandona el DDPM propio en favor de SD 1.5 + LoRA.
- **Configuración y datos:**
  - 2 clases (agi_pelikano, ai_roun) × 8 imágenes;
  - 256 px;
  - 20 actualizaciones.
- **Resultados:** entrenamiento sin errores; 1 594 368 parámetros LoRA.
- **Limitaciones:** solo prueba la factibilidad técnica, no la calidad.
- **Decisión:** seguir con LoRA.
- **Evidencia:** `02_Prueba_Entrenamiento_LoRA.ipynb`, `resultados/smoke_test/20261118_100854/`.

### 6.4 nb 03: comparación de resolución
- **Objetivo:** decidir entre 256 y 512 px.
- **Resultados [Medido]:**

  | Resolución | s/actualización | VRAM |
  |---|---|---|
  | 256 px | 1,606 | 1,748 GiB |
  | 512 px | 1,274 | 1,933 GiB |

- **Limitaciones:**
  - factibilidad, no calidad;
  - **no hay notebook ejecutado guardado**, solo el JSON de resultados.
- **Decisión:** 512 px, la resolución nativa de SD 1.5.
- **Evidencia:** `03_Comparacion_Resoluciones_LoRA.ipynb` (fuente; sin copia ejecutada), `resultados/comparacion_resoluciones/20261118_105218/comparacion_final.json`.

### 6.5 nb 04: selección de clases y *augmentation*
- **Objetivo:** elegir clases diversas y fijar el *augmentation*.
- **Configuración:**
  - puntuación automática de diversidad;
  - exclusiones visuales;
  - prueba de simetría para decidir el volteo.
- **Resultados:**
  - 7 clases (sección 4.2);
  - manifiesto v2, con train/val/test de 874/95/100 imágenes y 336/38/44 grupos;
  - sin volteo horizontal.
- **Prompts originales:** «a traditional Sikka ikat textile motif, {nombre} pattern, flat graphic design».
- **Limitaciones:** la partición seguía siendo por `grupo_rf` (sección 4.5).
- **Evidencia:** `04_Seleccion_Clases_y_Augmentation.ipynb`, `<PROYECTO>/resultados_seleccion_augmentation/20261118_134028/`.

### 6.6 nb 05: piloto B, LoRA condicionado con nombres de clase
- **Objetivo:** primer entrenamiento real con las 7 clases.
- **Hipótesis:** el nombre de la clase en el prompt bastará para condicionar.
- **Configuración:**
  - 300 actualizaciones;
  - r = 8;
  - prompts con el nombre del motivo.
- **Resultados [Medido]:**
  - 583 s de entrenamiento, 1,258 s por actualización;
  - VRAM de 2,188 GiB (reservada 3,098 GiB);
  - ε-MSE de validación de 0,16898 a 0,16569 (−1,95 %).
- **Errores:** de las 3 ejecuciones de validación, 1 quedó incompleta.
- **Conclusión:** el entrenamiento funciona, pero hacía falta medir si el modelo distingue clases.
- **Evidencia:** `05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb`, `resultados/piloto_lora_condicionado/20261118_145414/`.

### 6.7 nb 06: diagnóstico del condicionamiento
- **Objetivo:** averiguar si el modelo distingue las categorías.
- **Problema:** las muestras de B se parecían entre categorías.
- **Método:**
  - métrica de **sensibilidad al condicionamiento** (sección 8.2);
  - correlación entre categorías con la misma semilla;
  - análisis de los embeddings de CLIP de los nombres.
- **Resultados [Medido]:**
  - sensibilidad de 16,8 % en el modelo base y 27,4 % en B (azar: 14,3 %);
  - correlación entre categorías con la misma semilla de 0,82.
- **Conclusión documentada:** los nombres sikka no condicionan a CLIP.
- **Decisión:** escribir descripciones visuales por categoría.
- **Evidencia:** `06_Diagnostico_Condicionamiento.ipynb`, `resultados/diagnostico_condicionamiento/20261118_152223/`.

### 6.8 nb 07: modelo C, prompts descriptivos
- **Objetivo:** entrenar con descripciones visuales.
- **Hipótesis:** CLIP entiende las descripciones y la sensibilidad subirá.
- **Configuración:**
  - 600 actualizaciones;
  - la misma configuración que en 5.2, con partición v2.
- **Resultados [Medido]:**
  - 2387 s de entrenamiento, 1,333 s por actualización;
  - ε-MSE de validación de 0,16898 a 0,16522 (−2,23 %).
  - Sensibilidad con prompts descriptivos:

    | Modelo | A (base) | B | C300 | C |
    |---|---|---|---|---|
    | Sensibilidad | 28,4 % | 37,9 % | 62,1 % | 77,9 % |

  - Con los prompts originales: A 16,8 %, B 27,4 %.
  - Correlación entre categorías: 0,817 en B con prompt original y 0,547 en C.
- **Limitaciones:**
  - C entrenó 600 actualizaciones y B 300, así que la comparación justa es **B frente a C300**: 37,9 % frente a 62,1 %;
  - la validación v2 está contaminada (sección 4.5).
- **Observación visual exploratoria:** las figurativas son reconocibles; las geométricas tienden a celosía.
- **Decisión:** C pasa a ser la línea base.
- **Evidencia:** `07_Entrenamiento_LoRA_Prompts_Descriptivos.ipynb`, `resultados/piloto_prompts_descriptivos/20261127_144344/`, adaptador `lora/piloto_prompts_descriptivos/20261127_144344/mejor/`.

### 6.9 nb 08: modelo D, embeddings aprendibles de clase
- **Objetivo:** probar si un token aprendido por clase mejora la fidelidad.
- **Hipótesis:** un vector propio por clase captura rasgos que el texto no describe.
- **Configuración:**
  - 7 × 768 = 5376 parámetros;
  - lr 5·10⁻⁴;
  - 300 actualizaciones sobre C.
- **Resultados [Medido]:**

  | Métrica | D | C | D0 |
  |---|---|---|---|
  | ε-MSE de validación | 0,16516 (−0,04 % frente a C) | — | — |
  | Sensibilidad | 80,0 % (IC 71–88) | 77,9 % (IC 69–86) | 70,5 % |
  | kNN-HOG | 31,4 % | 31,4 % | 37,1 % |

  - El techo de kNN-HOG en fotos reales de validación es 69,5 %.
- **Conclusión:** la mejora queda dentro del IC y no se ve en la imagen.
- **Decisión:** **D no sustituye a C.**
- **Evidencia:** `08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb`, `resultados/motiflora_tokens_clase/20261127_185636/`.

### 6.10 nb 09: diagnóstico del *augmentation*
- **Objetivo:** saber si el recorte central impide aprender la estructura global.
- **Resultados [Medido]:**
  - el modelo ve siempre el 64,3 % central del lado;
  - diferencia entre objetivo y controles en estructura de −0,005 (IC −0,0101; −0,0002);
  - PSNR del VAE de 24,4–34,0 dB;
  - ALT_ROT_PAD añade un 14,8 % de relleno;
  - hay unos 47–50 `grupo_rf` por clase.
- **Limitaciones:** la plantilla de revisión visual (497 filas) quedó vacía.
- **Decisión:** **no ejecutar el nb 10** y mantener C.
- **Evidencia:** `09_Diagnostico_Augmentation_Estructural.ipynb`, `resultados/diagnostico_augmentation/20261129_141450/`.

### 6.11 nb 11: evaluación «final» en test (HISTÓRICA, no independiente)
- **Objetivo:** evaluación única en test con el protocolo congelado.
- **Configuración:**
  - protocolo congelado (SHA `9f7263f0…`);
  - modelos A, B, C y D;
  - 70 imágenes generadas por modelo (10 semillas × 7).
- **Resultados [Medido]:**
  - Sensibilidad en test: A 31,0 %, B 43,0 %, **C 70,0 % (IC 58,4–81,4)**, D 72,0 %.
    - C por grupo: figurativas 92,5 %, geométricas 55,0 %.
  - ε-MSE en test de C: 0,16256.
  - kNN-HOG sobre las generadas: A 22,86 %, B 20,00 %, C 31,43 %, D 32,86 %.
  - kNN-HOG de C por clase (% de 10):

    | Clase | burung | manu_ata_bian | laa_waler | talin | turan_rua | ruha | sese_weor |
    |---|---|---|---|---|---|---|---|
    | kNN-HOG (%) | 20 | 90 | 50 | 50 | 0 | 10 | 0 |

  - Distancia de Hellinger de color: C 0,59, frente a 0,27 entre fotos reales.
  - Memorización: 0/280 (correlación máxima 0,19; umbral 0,632).
  - Tiempo: 3,07 s por imagen en lotes de 5 y 3,55 s con lote 1; VRAM 2,53 GiB.
- **Observación visual exploratoria** (un solo revisor, no ciego):
  - ruha: ciervos en casi 10 de 10;
  - manu_ata_bian: unas 7 de 10;
  - burung: aproximadamente la mitad;
  - geométricas: celosía y sesgo púrpura.
- **Problema descubierto después:** 46 de 100 fotos de test pertenecen a piezas de train.
- **Conclusión:** los valores **sirven como histórico**, pero no como evidencia de generalización.
- **Evidencia:** `11_Evaluacion_Modelo_Generativo.ipynb`, `resultados/evaluacion_final/20261129_143300/`.

### 6.12 nb 11b: validación visual
- **Objetivo:** preparar la evaluación humana y desglosar la sensibilidad.
- **Resultados [Medido]:**
  - 70 imágenes y una galería HTML ciega;
  - sensibilidad por clase, val/test (%):

    | Clase | burung | manu_ata_bian | laa_waler | talin | turan_rua | ruha | sese_weor | figurativas | geométricas |
    |---|---|---|---|---|---|---|---|---|---|
    | val (%) | 93,75 | 100 | 53,33 | 83,33 | 54,55 | 92,31 | 71,43 | 94,59 | 67,24 |
    | test (%) | 78,57 | 100 | 25,00 | 92,86 | 52,94 | 100 | 53,85 | 92,50 | 55,00 |

- **Limitaciones:**
  - la **plantilla humana está vacía**;
  - CLIPScore y LPIPS no se calcularon porque requerían descargar modelos.
- **Evidencia:** `11b_Validacion_Visual_Modelo_C.ipynb`, `resultados/validacion_visual/20261129_160055/`.

### 6.13 nb 13: novedad y memorización (superado por 13b)
- **Objetivo:** detectar si C copia fotos de train.
- **Configuración:**
  - 70 generadas × 874 fotos de train × 8 detectores = 489 440 comparaciones;
  - calibración con 2002 consultas positivas (13 transformaciones × 154 fotos).
- **Resultados:** 0/70 marcadas.
- **Problema:** **ningún detector era fiable**. Su TPR era prácticamente 0 ante recortes y rotaciones: el resultado negativo no demostraba nada.
- **Decisión:** rehacer el análisis con alineación (13b) y con SSCD (14).
- **Evidencia:** `13_Evaluacion_Novedad_Memorizacion.ipynb`, `resultados/evaluacion_novedad/20261129_162032/`.

### 6.14 nb 13b: novedad con alineación (ejecución de referencia de 13)
- **Método:** NCC (correlación cruzada normalizada) con alineación por búsqueda de desplazamiento y escala.
- **Resultados [Medido]:**
  - 8 pares duplicados dentro de train;
  - NCC máxima de una generada: 0,56;
  - mediana de val real: 0,607;
  - las **616 copias conocidas** superan el máximo de las generadas (AUC 1,000);
  - el 60 % de las fotos reales de val se parecen a train más que cualquier generada;
  - recuperación rank-1 de transformadas de train: 88 %;
  - 0/70 marcadas;
  - 114 de 874 fotos de train y 14 de 95 de val tienen una pareja con NCC ≥ 0,8, lo que apunta a fugas.
- **Conclusión:** no hay copias, y aparece la **primera evidencia de fuga** entre particiones.
- **Evidencia:** `13b_Deteccion_Copias_Alineacion.ipynb`, `resultados/evaluacion_novedad_alineada/20261129_163358/`.

### 6.15 nb 14: auditoría de independencia con SSCD
Se detalla en la sección 9.
- **Resultados [Medido]:**
  - umbral limpio de 0,688 y umbral pesimista de 0,973;
  - TPR del 97–100 %;
  - máximo de las generadas 0,612;
  - **0/70** por encima de cualquiera de los umbrales;
  - 473 pares train–train y 93 val–train;
  - umbral para «misma pieza» τ_SSCD de 0,827.
- **Evidencia:** `14_Auditoria_Independencia_SSCD.ipynb`, `resultados/auditoria_independencia/20261129_164733/`, modelo `<MODELOS>/sscd/sscd_disc_mixup.torchscript.pt` (procedencia en `<MODELOS>/sscd/PROCEDENCIA.md`).
- **Nota:** todo el análisis 11/13/13b/14 se hizo con el modelo **C** (partición v2), **no con C_v3**.

### 6.16 nb 14b: validación auditada
- **Objetivo:** recalcular la sensibilidad excluyendo las fotos de val contaminadas.
- **Resultados [Medido]:**
  - C: 77,9 % completa; 75,4 % estricta (n = 69); 81,4 % estricta + `grupo_rf` (n = 59);
  - A estricta: 23,2 %.
- **Conclusión:** la ventaja de C no se debía solo a la fuga.
- **Limitaciones:** no es una validación independiente nueva, es un subconjunto.
- **Evidencia:** `14b_Sensibilidad_Validacion_Auditada.ipynb`, `resultados/validacion_auditada/20261129_165700/`.

### 6.17 nb 15: reagrupación por pieza física
- **Resultados [Medido]:**
  - 1069 imágenes;
  - 1614 pares con evidencia;
  - 378 componentes automáticos (máximo 12 fotos);
  - 168 pares E3 para revisar.
- **Limitaciones:** las plantillas de revisión E3 y E2 quedaron sin rellenar en CSV; la revisión se reflejó en el nb 15b.
- **Evidencia:** `15_Evidencias_Por_Pieza.ipynb`, `resultados/reagrupacion_pieza/20261129_170342/`.

### 6.18 nb 15b: manifiesto v3 (pieza)
- **Resultados [Medido]:**
  - 296 piezas y 274 bloques;
  - precisión de la regla E2 del 94 %;
  - contaminación según la tabla de la sección 4.5;
  - piezas por clase: burung 50, manu 33, laa_waler 49, talin 31, turan 40, ruha 44, sese 50.
- **Evidencia:** `15b_Manifiesto_v3_Por_Pieza.ipynb`, `resultados/manifiesto_v3/20261129_170901/`.

### 6.19 nb 16: manifiesto v3 «definitivo» (declarado NO APTO)
- **Resultados:**
  - train 730 / 211 piezas, val 149 / 41, 185 reservadas, 5 en cuarentena;
  - la revisión pieza a pieza encontró que val seguía contaminada: 11 iguales, 14 dudosas, 16 limpias.
- **Decisión:** corregirlo en los nb 17–18.
- **Contiene:** `propuesta_linea_base_C_v3.md`.
- **Evidencia:** `16_Manifiesto_v3_Definitivo.ipynb`, `resultados/manifiesto_v3_definitivo/20261129_172136/` y `resultados/depuracion_validacion/` (dos ejecuciones).

### 6.20 nb 17: material de revisión de traspasos (dos rondas)
- **Resultados:** 25 traspasos propuestos, con 40 y 27 candidatas.
- **Evidencia:** `17_Depuracion_Validacion_Revision.ipynb` y sus carpetas en el registro.

### 6.21 nb 18 y 18b: manifiesto v3.1 (VIGENTE)
- **Resultados:** sección 4.6.
- **Errores:** tres ejecuciones FALLIDAS previas: AssertionError, conflicto con PZ0210 y un CSV mal delimitado.
- **Decisiones humanas:** 4 piezas pasadas a train por el usuario y 2 por la revisión del 18b.
- **Limitaciones:** sigue siendo de uso exploratorio y es pequeño.
- **Evidencia:** `18_Manifiesto_v3_1_Validacion_Depurada.ipynb`, `18b_Revision_Resolucion_Original.ipynb`, `resultados/manifiesto_v3_1/20261129_195108/` y la ejecución previa `20261129_194341`.

### 6.22 nb 19: línea base C_v3 (MODELO VIGENTE)
- **Objetivo:** reentrenar C con la partición por pieza v3.1.
- **Hipótesis:** sin fugas se obtiene un modelo comparable, y una medición honesta.
- **Configuración:** sección 5.2.
- **Resultados [Medido]:**
  - 1951 s de entrenamiento, 1,207 s por actualización;
  - VRAM de 2,188 GiB (reservada 3,154 GiB);
  - ε-MSE de validación de 0,16946 a **0,16507 (−2,59 %)** en el paso 600, con bajada monótona y brecha con train de unos 0,003.
  - Sensibilidad en val v3.1 (n = 75):

    | Modelo | A | C300 | **C_v3** | C original |
    |---|---|---|---|---|
    | Sensibilidad | 34,7 % | 46,7 % | **58,7 %** | 58,7 % |

    El valor de C original está **sesgado a su favor**, porque entrenó con piezas que ahora están en val.
  - kNN-HOG: 34,3 % (techo en fotos de val v3.1: ver `resumen.json`).
  - Diversidad HOG: 0,646.
  - Correlación geo–geo: 0,582.
  - Memorización: 0 muestras por encima del p95 val→train (0,2946); correlación máxima 0,206.
  - Reproducción de C original frente al nb 11: diferencia media de 2,4/255 y máxima de 13,5, atribuidas al tamaño de lote en fp16.
- **Observación visual exploratoria:**
  - ruha: 10 de 10;
  - humanos: unas 9 de 10;
  - aves: unas 6 de 10;
  - geométricas: celosía y sesgo púrpura.
- **Errores:** 2 ejecuciones de validación FALLIDAS antes de la definitiva.
- **Conclusión:** C_v3 es la **línea base honesta**. La sensibilidad baja respecto a C porque ahora la validación es limpia, no porque el modelo sea peor.
- **Decisión:** C_v3 es el modelo de referencia y el que se integra en la aplicación.
- **Evidencia:** `19_Linea_Base_C_v3.ipynb`, `resultados/linea_base_c_v3/20261129_201632/`, adaptador `lora/linea_base_c_v3/20261129_201632/mejor/`.

### 6.23 nb 20: diagnóstico de prompts estructurales
- **Objetivo:** ver si prompts que describen la estructura geométrica (variantes A, B y C) mejoran las geométricas **sin reentrenar**.
- **Hipótesis preregistrada:** alguna variante mejora kNN-HOG geo y reduce la correlación geo–geo.
- **Configuración:** 105 imágenes; 3,56 s por imagen.
- **Resultados [Medido]:**

  | Variante | A | B | C |
  |---|---|---|---|
  | kNN-HOG geo | 25 % | 30 % | 25 % |
  | Correlación geo–geo | 0,591 | 0,567 | 0,638 |

  - Píxeles púrpura en las geométricas: 28–35 %, frente a un 6 % aproximado en las reales.
- **Hallazgo:** **la semilla domina la composición**.
- **Conclusión:** ninguna variante cumplió el criterio preregistrado. Hubo mejoras parciales en laa_waler (variante B, óvalos en 2–3 de 5) y en talin.
- **Errores:** 2 ejecuciones FALLIDAS de validación.
- **Datos parciales:** el campo `estructura_distinta_de_otras_geo` de las plantillas por variante tiene 9 de 21 celdas rellenas sin evaluador identificado, así que no cuenta como evaluación humana.
- **Contiene:** `propuesta_experimento_21.md`.
- **Evidencia:** `20_Diagnostico_Prompts_Estructurales_Cv3.ipynb`, `resultados/diagnostico_prompts_estructurales/20261202_115539/` y dos ejecuciones de validación.

### 6.24 nb 21a–21g: auditoría geométrica y captions estructurales
- **Objetivo:** escribir una descripción (caption) por imagen que detalle su estructura, para entrenar con ella.
- **Resultados [Medido]:**
  - auditoría 21a: 129 piezas geométricas y 456 imágenes; la pieza PZ0133 es el 20,2 % de talin; el púrpura en el train real es 4,37 %;
  - versiones v1 a v5: 804 imágenes, 80 captions distintas, máximo de 59 tokens.
- **Fuentes de las captions:** propuestas generadas con asistentes de IA y decisiones del usuario. **No se verificaron imagen por imagen.**
- **Evidencia:** notebooks `21a_Auditoria_Estructural_Train.ipynb` a `21g_Captions_v5_Verificacion_Final.ipynb`, carpeta `captions_exp21/` y ejecuciones 21a–21g del registro.

### 6.25 nb 21: E21, entrenamiento con captions estructurales
- **Autorización:** del usuario, el 2026-12-02.
- **Configuración:** igual que C_v3, con captions en lugar de un prompt por clase.
- **Resultados [Medido]:**
  - 600 actualizaciones en 2130 s;
  - ε-MSE de validación 0,16511 (C_v3: 0,16507);
  - sensibilidad 54,7 % (C_v3: 58,7 %).
- **Evidencia:** `21_Entrenamiento_Captions_Estructurales.ipynb`, `resultados/exp21_entrenamiento_captions/20261202_195715/`, adaptador `lora/exp21_captions_estructurales/20261202_195715/`.

### 6.26 nb 21h: análisis E21 frente a C_v3
- **Resultados [Medido]** (`resultados/exp21_analisis/20261202_213821/resumen.json`):

  | Métrica | C_v3 | E21 | Referencia real |
  |---|---|---|---|
  | kNN-HOG geométricas | 25,0 % | 27,5 % | — |
  | kNN-HOG figurativas | 46,7 % | 53,3 % | — |
  | Correlación geo–geo (↓ mejor) | 0,582 | 0,607 | — |
  | Diversidad HOG geo | 0,583 | 0,615 | — |
  | Púrpura en geométricas | 32,5 % | 35,3 % | 6,1 % |
  | ε-MSE de validación (paso 600) | 0,16507 | 0,16511 | — |
  | Memorización sobre umbral | 0 | 0 | — |

- **Conclusión:** E21 no mejora la estructura (la correlación geo–geo empeora) ni el color. Las subidas de kNN equivalen a 1–2 imágenes y están dentro del ruido.
- **Decisión:** cierre el 2026-12-02 por decisión del usuario. **C_v3 sigue como línea base; E21 queda como exploratorio.**
- **Evaluación humana:** pendiente; las plantillas están vacías.
- **Evidencia:** `21h_Analisis_Exp21_vs_Cv3.ipynb`, `informe_exp21.md`, `CIERRE_EXPERIMENTO_21.md`.

### 6.27 nb 21i: material de evaluación ciega E21 frente a C_v3
- **Contenido:** 140 imágenes en una galería ciega con clave separada.
- **Estado:** las **calificaciones están PENDIENTES**; la plantilla `plantilla_evaluacion_ciega.csv` tiene 0 celdas de puntuación rellenas.
- **Evidencia:** `21i_Evaluacion_Ciega_Exp21.ipynb`, `resultados/exp21_evaluacion_ciega/20261202_222327/`.

### 6.28 nb 22a: diagnóstico de muestreo por pieza (E22 preparado y aplazado)
- **Objetivo:** reducir el dominio de las piezas con muchas fotos ponderando el muestreo por pieza.
- **Resultados [Medido]:**
  - se reconstruyó exactamente el calendario de C_v3;
  - piezas efectivas: 153,8 en C_v3 y 200,5 con α = 0,5;
  - talin pasa de 12,2 a 20,5 piezas efectivas;
  - el peso de PZ0133 baja del 20 % al 9,8 %;
  - solo la variante α = 0,5 cumple todos los criterios.
- **Estado:** **no se entrenó**.
- **Evidencia:** `22a_Diagnostico_Muestreo_Por_Pieza.ipynb`, `resultados/diagnostico_muestreo_pieza/20261202_221621/` (`PROPUESTA_EXPERIMENTO_22.md`).

### 6.29 E23: propuesta (NO EJECUTADO)
- **Propuesta:**
  - 1200 actualizaciones desde cero, unas 2 h;
  - criterio preregistrado;
  - probabilidad de éxito estimada baja o moderada.
- **Alternativas analizadas:** img2img (se ejecutó como el exp 24) y ControlNet (requiere descargar entre 0,7 y 1,4 GB, sin autorizar).
- **Evidencia:** `resultados/propuesta_exp23_y_alternativas/20261202_223500/PROPUESTA.md`.

### 6.30 nb 24: factibilidad img2img con plantillas
Se trata en profundidad en la sección 11.
- **Evidencia:** `24_Factibilidad_Img2Img_Plantillas_Cv3.ipynb`, `resultados/img2img_plantillas/20261202_225046/` (`INFORME.md`).

### 6.31 app_demo: aplicación Gradio de demostración
- **Contenido:** app local (`app/motiflora_app.py`, escucha en 127.0.0.1:7860) con el **modelo C**, no C_v3; unos 3,5 s por imagen.
- **Evidencia:** `resultados/demo_app/20261129/`. Cada PNG lleva un JSON con la semilla, el prompt, el adaptador y el SHA del LoRA.

### 6.32 informe_dataset (INCOMPLETO)
- **Estado:** 6 de 11 celdas ejecutadas.
- **Evidencia:** `<PROYECTO>/resultados_informe_dataset/`.

### 6.33 Integración en Kantu Textiles, reproducibilidad, rendimiento y demostración (fuera del registro de notebooks)
- **Objetivo:** servir C_v3 desde una API y consumirla desde el frontend de Kantu Textiles.
- **Configuración:**
  - backend FastAPI en WSL con la GPU local;
  - frontend estático en Vercel;
  - detalles en la sección 14.
- **Reproducibilidad [Medido]:**
  - `probar_modelo.py --lote` reproduce 42 imágenes de referencia con **diferencia 0,00**;
  - en imágenes sueltas frente a las referencias, la diferencia media es de 0,14–0,79/255 en la guiada y de unos 1,4/255 en la libre, con un máximo cercano a 10/255 en talin. Se atribuye a la diferencia de lote en fp16.
- **Rendimiento en GPU [Medido]:**
  - tanda de 16 imágenes en 53,7–58,4 s (unos 3,3–3,8 s por imagen);
  - pico de VRAM de 3,3–3,8 GiB de 8;
  - ráfaga de 6 peticiones simultáneas: 3 respuestas 201 y 3 respuestas 503 «ocupado», sin errores de memoria.
- **Pruebas automáticas:** 81 pruebas correctas y 1 prueba con GPU, ejecutadas con un runner propio basado en la biblioteca estándar, porque pytest no está instalado en el entorno.
- **Ejecución local del 2026-12-04:**
  - burung, semilla 1000: 5,1 s;
  - talin guiada con la plantilla B, semilla 1000: 3,1 s, con diferencia de 0,17/255 frente a la referencia;
  - lote de 4: 13,4 s.
- **Demostración temporal por túnel Cloudflare** (preparada para la presentación del 2026-12-05):
  - latencia mediana de `/salud`: 295 ms;
  - imagen libre en 4,6 s y guiada en 3,0 s;
  - lote de 4 desde el navegador en 18,8 s;
  - se verificó el flujo completo origen Vercel → CORS → clave;
  - 24 de 25 comprobaciones de seguridad correctas. La restante devolvió 400 en lugar de 404, que igualmente es un rechazo.
- **Estado actual:**
  - túnel y backend **detenidos el 2026-12-04**;
  - el sitio en Vercel sigue apuntando a la URL caducada del túnel (sección 14.6).
- **Limitaciones:**
  - es un prototipo, no un servicio de producción;
  - sin autenticación real por usuario;
  - la GPU es un portátil personal.
- **Evidencia:** repositorio de Kantu Textiles, rama `integracion-motiflora-cv3`: `docs/INTEGRACION_MODELO.md`, `docs/GUIA_COMPANERO.md`, `backend/probar_modelo.py` y `backend/tests/`.


---

## 7. Comparación entre modelos

### 7.1 Tabla comparativa

| Modelo | Partición | Actualizaciones | ε-MSE val | Sensibilidad (val propia) | kNN-HOG | Correlación entre categorías | Memorización | Estado |
|---|---|---|---|---|---|---|---|---|
| A (upstream DPO, sin LoRA) | — | 0 | 0,16898 (v2) / 0,16946 (v3.1) | 16,8 % nombres; 28,4 % descr. (v2); 34,7 % (v3.1) | 22,86 % (test hist.) | — | — | referencia |
| B (nombres) | v2 | 300 | 0,16569 | 27,4 % nombres; 37,9 % descr. | 20,00 % (test hist.) | 0,817 | — | descartado |
| C (descripciones) | v2 | 600 | 0,16522 | 77,9 % (v2, contaminada) | 31,43 % (test hist.) | 0,547 | 0/70 SSCD | sustituido por C_v3 |
| D (C + tokens) | v2 | 600 + 300 | 0,16516 | 80,0 % (v2) | 32,86 % (test hist.) | — | — | no adoptado |
| **C_v3** | **v3.1** | **600** | **0,16507** | **58,7 % (v3.1)** | 34,3 % (v3.1); geo 25,0 % | geo–geo 0,582 | 0 (p95) | **vigente** |
| E21 (captions) | v3.1 | 600 | 0,16511 | 54,7 % (v3.1) | geo 27,5 %; fig 53,3 % | geo–geo 0,607 | 0 | exploratorio |
| C_v3 + img2img (s = 0,80) | v3.1 | — | — | — | 42 % (guiada) | 0,20–0,31 | 0 | modalidad guiada |

*Fuentes:* las de las secciones 6.6–6.30.

### 7.2 Comparaciones que NO son válidas

1. **C (77,9 %) frente a C_v3 (58,7 %).** Se midieron en validaciones distintas. La de C (v2) estaba contaminada con piezas de train. La caída no significa que C_v3 sea peor; con la validación v3.1, C original también da 58,7 %, y además ese valor está sesgado a su favor.
2. **B frente a C.** Tienen presupuestos distintos (300 frente a 600 actualizaciones). La comparación justa es B frente a C300: 37,9 % frente a 62,1 %.
3. **El nb 11 (test) frente a cualquier valor en v3.1.** El test histórico está contaminado y ya se usó.
4. **kNN-HOG entre ejecuciones.** El techo depende del conjunto de referencia (69,5 % en val v2; distinto en v3.1) y del número de muestras.
5. **ε-MSE entre particiones.** La ε-MSE de v2 y la de v3.1 se calculan sobre imágenes distintas.
6. **Libre frente a guiada en kNN-HOG.** En la guiada, la plantilla aporta estructura que el descriptor HOG detecta; no mide lo mismo que la generación desde texto.

### 7.3 Por qué se mantuvo C_v3 y por qué E21 no lo sustituyó

- **C_v3 es el único modelo entrenado y validado sin fuga conocida.** Su partición separa piezas físicas, mientras que C y D usaron v2.
- **E21 no mejora con claridad ningún criterio relevante:**
  - sensibilidad −4 pt (3 fotos de 75);
  - ε-MSE prácticamente igual;
  - la estructura geométrica no mejora: la correlación geo–geo sube de 0,582 a 0,607, cuando lo deseable es que baje;
  - el púrpura empeora (35,3 % frente a 32,5 %).
- **Las mejoras de kNN de E21 están dentro del ruido.** +2,5 pt en geométricas y +6,6 pt en figurativas equivalen a 1–2 imágenes sobre 40 y 30.
- **Las captions no se verificaron imagen por imagen**, así que E21 añade una fuente de error no cuantificada.
- **Hay un criterio de parsimonia:** a igualdad de resultados, se prefiere el modelo más simple (un prompt por clase) y que ya se puede reproducir en la aplicación.

La decisión se tomó el 2026-12-02 y consta en `resultados/exp21_analisis/20261202_213821/CIERRE_EXPERIMENTO_21.md`.

---

## 8. Métricas calculadas

Cada métrica se describe con doce puntos:
1. qué mide;
2. cómo se calcula;
3. entrada;
4. unidad o rango;
5. referencia;
6. dónde se calculó;
7. valores principales;
8. lectura correcta;
9. qué no significa;
10. limitaciones;
11. incertidumbre;
12. evidencia.

### 8.0 Guía rápida de lectura de las métricas principales

| Métrica | Pregunta que responde | Mejor si… | Advertencia principal |
|---|---|---|---|
| ε-MSE de validación | ¿Predice bien el modelo el ruido añadido a fotos reales de validación? | menor | Una ε-MSE más baja no implica imágenes mejores |
| Sensibilidad al condicionamiento | ¿El prompt de la categoría correcta ayuda más que el de las otras seis? | mayor (azar: 14,3 %) | Se mide con fotos reales; no es la exactitud de las imágenes generadas |
| kNN-HOG | ¿Los bordes de la imagen generada se parecen a fotos reales de la categoría pedida? | mayor (techo: fotos reales) | Indicador automático de contornos, no juicio humano; unos ±15 pt por clase |
| Correlación entre categorías | ¿Categorías distintas producen la misma composición con la misma semilla? | menor | Un valor bajo no garantiza fidelidad |
| % de píxeles púrpura | ¿El color se parece al de las fotos reales? | cercano al 4–6 % real | No mide la forma del motivo |
| SSCD | ¿Es la imagen generada una copia, quizá transformada, de una foto de train? | por debajo del umbral calibrado (0,688) | Solo se aplicó al modelo C, no a C_v3 |
| Correlación con la plantilla (img2img) | ¿Cuánto conserva la imagen guiada la estructura de la plantilla? | intermedia (≈ 0,6 con s = 0,80) | Muy alta significa calco de la plantilla; no es memorización de fotos |

### 8.1 ε-MSE de validación (pérdida de difusión)

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Error del modelo al predecir el ruido añadido a imágenes reales de validación |
| 2 | Cálculo | MSE entre ε real y ε predicho, promedio en *t* ∈ {100, 300, 500, 700, 900} con ruido fijo (determinista) |
| 3 | Entrada | Latentes `mean` de las fotos de val y su prompt de clase |
| 4 | Rango | ≥ 0; en la práctica, en torno a 0,16–0,17 |
| 5 | Referencia | Modelo sin LoRA (upstream): 0,16898 (v2), 0,16946 (v3.1) |
| 6 | Dónde | nb 05, 07, 08, 11 (test), 19, 21 |
| 7 | Valores | B 0,16569; C 0,16522; D 0,16516; **C_v3 0,16507 (−2,59 %)**; E21 0,16511 |
| 8 | Lectura | Una bajada monótona sin repunte indica que no hay sobreajuste según esta métrica. Sirve para elegir el checkpoint |
| 9 | No significa | **Una ε-MSE más baja no implica imágenes mejores.** C_v3 y E21 difieren en 0,00004 y sus imágenes difieren claramente en color y estructura. Además, la mayor parte del error a *t* alto es irreducible |
| 10 | Limitaciones | Poco sensible (variación de 2–3 %); no ve la estructura global |
| 11 | Incertidumbre | No se calculó un IC para la ε-MSE |
| 12 | Evidencia | `validacion.csv`, `validacion_por_imagen.csv` y `resultado_entrenamiento.json` en cada carpeta de entrenamiento |

### 8.2 Sensibilidad al condicionamiento

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Si el modelo «reconoce» la categoría de una foto real: el ruido se predice mejor con el prompt correcto que con los de las otras 6 categorías |
| 2 | Cálculo | Para cada foto real y cada una de 8 configuraciones (*t* 200/400/600/800 × 2 ruidos) se calcula la ε-MSE con los 7 prompts. Acierto = la clase correcta tiene la menor ε-MSE. Resultado: % de aciertos. IC por bootstrap remuestreando `grupo_rf` |
| 3 | Entrada | Fotos reales de val (o del test histórico en nb 11) |
| 4 | Rango | 0–100 % |
| 5 | Referencia | Azar: 1/7 = 14,3 % |
| 6 | Dónde | nb 06, 07, 08, 11, 11b, 14b, 19, 21h |
| 7 | Valores | v2: A 28,4, B 37,9, C 77,9, D 80,0. v3.1: A 34,7, C300 46,7, **C_v3 58,7**, E21 54,7. Test histórico: C 70,0 (IC 58,4–81,4) |
| 8 | Lectura | Grado en que el texto **condiciona** de forma específica la predicción del modelo |
| 9 | No significa | **No es la exactitud (accuracy) de las imágenes generadas.** No dice si una imagen de *talin* parece *talin*: se mide sobre fotos reales, no sobre generadas |
| 10 | Limitaciones | Depende de los prompts. Con fuga entre particiones se infla. Con 22 piezas en val v3.1 es muy variable |
| 11 | Incertidumbre | IC de ±10–12 pt en el test histórico. En v3.1 no hay IC transcrito en este informe |
| 12 | Evidencia | `sensibilidad_condicion.csv`, `sensibilidad_por_timestep.csv`, `sensibilidad_checkpoints.csv`, `perdidas_sensibilidad.npz` |

### 8.3 kNN-HOG sobre las imágenes generadas

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Si la imagen generada «cae» entre fotos reales de la categoría pedida según sus bordes |
| 2 | Cálculo | Descriptores HOG (histogramas de gradientes orientados) normalizados; clasificador de k vecinos más cercanos con k = 5 sobre las fotos de train; % de generadas asignadas a la clase pedida |
| 3 | Entrada | 10 generadas por clase y modelo (en nb 24, 6 por plantilla) |
| 4 | Rango | 0–100 % |
| 5 | Referencia | Azar: 14,3 %. Techo con fotos reales: 69,5 % en val v2; en v3.1, `knn_techo_val_v3_1` en `resultados/linea_base_c_v3/20261129_201632/resumen.json` |
| 6 | Dónde | nb 07, 08, 11, 19, 20, 21h, 24 |
| 7 | Valores | Test histórico: C 31,43 %, D 32,86 %. C_v3 34,3 % (geo 25,0 %, fig 46,7 %). E21 geo 27,5 %, fig 53,3 %. Guiada s = 0,80: 42 % |
| 8 | Lectura | Indicador **aproximado** de parecido estructural con la categoría |
| 9 | No significa | **No es una puntuación de calidad humana** ni de fidelidad cultural. Una imagen puede ser bella y textil y fallar en kNN, o lo contrario |
| 10 | Limitaciones | Hay una brecha de dominio entre fotos y generaciones. Es sensible al color y a la escala del motivo. Con k = 5 y 10 muestras es muy ruidosa |
| 11 | Incertidumbre | Unos ±15 pt por clase con 10 muestras (advertido en el nb 11) |
| 12 | Evidencia | `metricas_exploratorias_por_clase.csv` (nb 19), `metricas_por_clase.csv` (nb 21h), tablas del nb 11 y del nb 24 |

### 8.4 Diversidad HOG

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Variedad entre las imágenes generadas para una misma categoría |
| 2 | Cálculo | 1 − media de la similitud coseno HOG entre todos los pares de generadas de la clase |
| 3 | Entrada | Generadas por clase |
| 4 | Rango | 0 (idénticas) a ~1 |
| 5 | Referencia | Diversidad de las fotos reales (no transcrita aquí) |
| 6 | Dónde | nb 11, 19, 21h, 24 |
| 7 | Valores | C_v3 0,646 (global), 0,583 (geo); E21 geo 0,615. nb 24: libre 0,99 frente a guiada 0,01 (s = 0,25) … 0,59 (s = 0,80) … 0,86 (s = 0,90) |
| 8 | Lectura | Una diversidad baja indica colapso o copia de la plantilla |
| 9 | No significa | Más diversidad no es mejor por sí misma: el ruido puro tiene diversidad máxima |
| 10 | Limitaciones | Solo considera bordes. Las escalas no son comparables entre nb 24 y nb 19 (normalización distinta) |
| 11 | Incertidumbre | Sin IC |
| 12 | Evidencia | Las mismas tablas que kNN-HOG |

### 8.5 Correlación en gris entre categorías con la misma semilla

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Si categorías distintas producen la **misma composición** cuando comparten semilla |
| 2 | Cálculo | Correlación de Pearson de las imágenes en gris entre pares de categorías con la misma semilla, promediada (geo–geo, fig–fig) |
| 3 | Entrada | Generadas con las mismas semillas para las 7 clases |
| 4 | Rango | −1 a 1; **cuanto menor, mejor** diferenciadas |
| 5 | Referencia | Plantillas de nb 24 entre sí: 0,05–0,21 |
| 6 | Dónde | nb 06, 07, 19, 20, 21h, 24 |
| 7 | Valores | B 0,82 / 0,817; C 0,547; C_v3 geo–geo 0,582; E21 0,607; nb 20: 0,567–0,638; **guiada 0,20–0,31** frente a libre 0,59 |
| 8 | Lectura | Un valor alto significa que la semilla domina sobre la categoría |
| 9 | No significa | Una correlación baja no garantiza fidelidad: pueden ser distintas y todas incorrectas |
| 10 | Limitaciones | Es sensible al brillo global y al encuadre |
| 11 | Incertidumbre | Sin IC |
| 12 | Evidencia | `variacion_entre_categorias.csv`, `similitud_entre_categorias.csv` |

### 8.6 Color: porcentaje de púrpura, χ² en H-S y distancia de Hellinger

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | El sesgo cromático de las generadas frente a las fotos reales |
| 2 | Cálculo | % de píxeles cuyo tono HSV cae en el rango púrpura (definido en nb 20/21h). Distancia de Hellinger entre histogramas de color (nb 11). χ² entre histogramas H-S por clase (nb 21h) |
| 3 | Entrada | Generadas y fotos reales de la misma clase |
| 4 | Rango | 0–100 % para el púrpura; 0–1 para Hellinger; ≥ 0 para χ² |
| 5 | Referencia | Fotos reales: púrpura del 4,37 % (train, nb 21a) y del 6,1 % (geo, nb 21h); Hellinger entre fotos reales 0,27 |
| 6 | Dónde | nb 11, 20, 21a, 21h, 24 |
| 7 | Valores | Púrpura en geo: C_v3 32,5 %, E21 35,3 %, libre en nb 24 38,4 %, nb 20 28–35 %; **guiada s = 0,80: 3,3 %**. Hellinger: C 0,59. χ²: por clase en `chi2_por_clase.csv`, no transcritos |
| 8 | Lectura | La generación libre tiene un sesgo púrpura fuerte que la guiada elimina, porque hereda la luminancia de la plantilla |
| 9 | No significa | No mide la fidelidad del motivo. Un color «correcto» no basta |
| 10 | Limitaciones | El umbral de tono es arbitrario. Las fotos reales varían por iluminación |
| 11 | Incertidumbre | Sin IC |
| 12 | Evidencia | `purpura_por_clase.csv`, `color_por_imagen.csv`, `chi2_por_clase.csv` (21h); tablas del nb 24 |

### 8.7 Similitud CLIP de los prompts (token EOS)

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Cuánto se diferencian para CLIP los textos de cada categoría |
| 2 | Cálculo | Coseno entre los embeddings del token final (EOS) de los prompts de clase |
| 3 | Entrada | Los 7 prompts (nombres o descripciones) |
| 4 | Rango | −1 a 1 |
| 5 | Referencia | Sin referencia fija |
| 6 | Dónde | nb 06 |
| 7 | Valores | Los valores numéricos están en los resultados del nb 06 y **no se transcriben** aquí. La conclusión documentada es que los nombres producen embeddings muy parecidos |
| 8 | Lectura | Explica por qué B no condicionaba |
| 9 | No significa | No es CLIPScore: no compara texto con imagen |
| 10 | Limitaciones | Considera solo el token EOS, mientras que la U-Net usa los 77 tokens |
| 11 | Incertidumbre | No aplica |
| 12 | Evidencia | `resultados/diagnostico_condicionamiento/20261118_152223/` |

### 8.8 Detectores clásicos de copia (nb 13 y 13b)

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Si una generada es una copia, posiblemente transformada, de una foto de train |
| 2 | Cálculo | 8 detectores (pHash, dHash, SSIM, correlación en gris, HOG, latente VAE, parches, puntuaciones z) en el nb 13. NCC alineada con búsqueda de desplazamiento y escala en el nb 13b |
| 3 | Entrada | 70 generadas de C × 874 fotos de train |
| 4 | Rango | Según el detector (NCC entre −1 y 1) |
| 5 | Referencia | Controles positivos: 2002 transformadas conocidas (13 transformaciones × 154 fotos); val real como referencia negativa |
| 6 | Dónde | nb 13, 13b |
| 7 | Valores | nb 13: TPR ≈ 0 ante recortes y rotaciones (detector inválido). nb 13b: máximo de las generadas 0,56; mediana de val 0,607; 616 copias por encima del máximo; AUC 1,000; rank-1 88 %; 0/70 marcadas |
| 8 | Lectura | Con el 13b las generadas se parecen a train **menos** que las fotos reales de otras telas |
| 9 | No significa | 0/70 con un detector de TPR ≈ 0 (nb 13) no demuestra nada |
| 10 | Limitaciones | Solo modelo C y 70 imágenes |
| 11 | Incertidumbre | Un 0/70 es compatible con una tasa real de hasta ~4 % (regla del 3/n) |
| 12 | Evidencia | `resultados/evaluacion_novedad/20261129_162032/`, `resultados/evaluacion_novedad_alineada/20261129_163358/` |

### 8.9 SSCD (detector de copias autosupervisado)

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | La similitud de «copia» entre dos imágenes, robusta a recortes, rotaciones y color |
| 2 | Cálculo | Descriptor de 512 dimensiones con L2 del modelo `sscd_disc_mixup` (ResNet50, DISC2021; Pizzi et al., 2022); similitud coseno. Preprocesado: lado corto a 288 y normalización ImageNet |
| 3 | Entrada | 70 generadas de C, 874 de train, 95 de val y transformadas de control |
| 4 | Rango | −1 a 1 |
| 5 | Referencia | Umbral limpio de 0,688 (p99 de los negativos de otra categoría); pesimista de 0,973. El README de SSCD menciona 0,75 en DISC, que **no se usó**: se recalibró |
| 6 | Dónde | nb 14 |
| 7 | Valores | TPR del 97–100 % (rec60 97 %, rot10 98 %); rank-1 89 %; generadas: máximo 0,612, mediana 0,504; val: mediana 0,759; 88,4 % de val por encima del máximo de las generadas; AUC 1,000; **0/70** |
| 8 | Lectura | El detector funciona: encuentra las copias conocidas y además encontró fugas reales entre particiones. Aun así, ninguna generada se acerca al umbral |
| 9 | No significa | No prueba que **ninguna** imagen futura sea una copia, ni dice nada de C_v3 |
| 10 | Limitaciones | Está entrenado con fotos naturales, no con textiles. Solo se aplicó a 70 imágenes del modelo C |
| 11 | Incertidumbre | Igual que en 8.8 (0/70) |
| 12 | Evidencia | `resultados/auditoria_independencia/20261129_164733/`; modelo con SHA `9f26bd4c…` en `<MODELOS>/sscd/` |

### 8.10 Control de memorización de C_v3 (correlación en gris con el vecino más cercano)

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Si alguna generada de C_v3 se parece a train más de lo que se parecen entre sí las fotos reales |
| 2 | Cálculo | Para cada generada, la correlación máxima en gris con train; se compara con el p95 de val real → train |
| 3 | Entrada | Generadas de C_v3 (y de E21 y nb 24) |
| 4 | Rango | −1 a 1 |
| 5 | Referencia | p95 val → train de 0,2946 (nb 19) |
| 6 | Dónde | nb 19, 21h, 24 |
| 7 | Valores | C_v3: 0 por encima del umbral, máximo 0,206. E21: 0. nb 24: 0 para C_v3; 2 falsos positivos en el control sin LoRA |
| 8 | Lectura | No hay indicios de memorización en C_v3 |
| 9 | No significa | Es un detector **más débil** que SSCD (sin alineación). No sustituye al nb 14 |
| 10 | Limitaciones | Pendiente: repetir SSCD sobre C_v3 |
| 11 | Incertidumbre | Sin IC |
| 12 | Evidencia | `memorizacion_vecinos.csv` (nb 19), `memorizacion.csv` (nb 21h) |

### 8.11 PSNR de reconstrucción del VAE

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Cuánto detalle se pierde al codificar y decodificar una foto con el VAE |
| 2 | Cálculo | PSNR entre la foto y su reconstrucción |
| 3 | Entrada | Fotos reales |
| 4 | Rango | dB, más es mejor |
| 5 | Referencia | Sin referencia fija |
| 6 | Dónde | nb 09 |
| 7 | Valores | 24,4–34,0 dB |
| 8 | Lectura | Fija un **techo** al detalle que puede tener cualquier imagen generada |
| 9 | No significa | No mide al modelo de difusión |
| 10 | Limitaciones | El PSNR no refleja bien la percepción |
| 11 | Incertidumbre | Rango, sin IC |
| 12 | Evidencia | `resultados/diagnostico_augmentation/20261129_141450/` |

### 8.12 Piezas efectivas

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | La diversidad real de telas vistas en el entrenamiento |
| 2 | Cálculo | 1 / Σ(cuota de exposición de cada pieza)² (inverso del índice de Herfindahl) |
| 3 | Entrada | Calendario de muestreo del entrenamiento |
| 4 | Rango | 1 al número de piezas |
| 5 | Referencia | 230 piezas en train v3.1 |
| 6 | Dónde | nb 22a |
| 7 | Valores | C_v3 153,8; con α = 0,5, 200,5; talin 12,2 → 20,5; PZ0133 20 % → 9,8 % |
| 8 | Lectura | Algunas piezas dominan el aprendizaje |
| 9 | No significa | Que el muestreo por pieza mejore las imágenes: E22 no se entrenó |
| 10 | Limitaciones | Diagnóstico sin efecto medido |
| 11 | Incertidumbre | No aplica (cálculo exacto) |
| 12 | Evidencia | `resultados/diagnostico_muestreo_pieza/20261202_221621/` |

### 8.13 Correlación con la plantilla y casi-copias (img2img)

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Cuánto conserva la generada de la plantilla y si llega a ser una mera copia de ella |
| 2 | Cálculo | Correlación en gris entre la plantilla y la generada; «casi-copia» cuando supera un umbral alto definido en el nb 24 |
| 3 | Entrada | 120 guiadas de C_v3 y 120 de control sin LoRA |
| 4 | Rango | −1 a 1 |
| 5 | Referencia | Control sin LoRA con s = 0,80: 0,83 |
| 6 | Dónde | nb 24 |
| 7 | Valores | s = 0,25: 0,99 (24/24 casi-copias); 0,45: 0,98 (24/24); 0,65: 0,89 (8/24); **0,80: 0,59 (0/24)**; 0,90: 0,32 (0) |
| 8 | Lectura | s = 0,80 conserva la estructura sin calcar la plantilla. C_v3 se aparta más de la plantilla que el modelo base, es decir, añade textura propia |
| 9 | No significa | Parecerse a la plantilla **no es memorización**: la plantilla es sintética y no pertenece a train (sección 9.5) |
| 10 | Limitaciones | Solo 8 plantillas y 3 semillas por combinación |
| 11 | Incertidumbre | Sin IC |
| 12 | Evidencia | `resultados/img2img_plantillas/20261202_225046/` (`INFORME.md`, `tablas/`) |

### 8.14 Rendimiento: tiempo y memoria

| # | Punto | Contenido |
|---|---|---|
| 1 | Qué mide | Coste de entrenamiento e inferencia |
| 2 | Cálculo | Cronómetro de pared; `torch.cuda.max_memory_allocated` y `nvidia-smi` |
| 3 | Entrada | RTX 5060 Laptop de 8 GB |
| 4 | Rango | s, GiB |
| 5 | Referencia | 8 GiB de VRAM |
| 6 | Dónde | nb 03, 05, 07, 11, 19, 20, 21; integración en Kantu |
| 7 | Valores | Entrenamiento de C_v3: 1951 s, 1,207 s por actualización, 3,15 GiB reservados. Inferencia: 3,07–3,56 s por imagen (notebooks); 3,3–3,8 s por imagen en tanda (API); pico de 3,3–3,8 GiB |
| 8 | Lectura | Viable en hardware de consumo |
| 9 | No significa | Que sea escalable: es una sola GPU y una inferencia a la vez |
| 10 | Limitaciones | Depende de la temperatura y la carga del portátil |
| 11 | Incertidumbre | Rangos observados |
| 12 | Evidencia | `resultado_entrenamiento.json`; pruebas de integración (sección 6.33) |

---

## 9. Originalidad y memorización

### 9.1 El problema

Un modelo de difusión afinado con unas 800 fotos, entre ellas varias fotos de la misma tela, puede aprender a **reproducir** esas telas en lugar de generar motivos nuevos. Eso tendría tres consecuencias:
- reduciría el valor creativo de la herramienta;
- plantearía dudas sobre derechos y atribución del patrimonio textil;
- invalidaría cualquier afirmación de «generación».

La pregunta operativa es: **¿alguna imagen generada es una copia, quizá recortada, girada o recoloreada, de una foto de entrenamiento?**

### 9.2 Procedimiento

1. **Primer intento (nb 13).** Ocho detectores clásicos y 489 440 comparaciones. La calibración con 2002 copias conocidas mostró que **no detectaban** copias recortadas o giradas (TPR ≈ 0). Lección metodológica: **un 0 de un detector sin validar no prueba nada**.
2. **Alineación (nb 13b).** NCC con búsqueda de alineación. Detectó las 616 copias de control (AUC 1,000) y encontró pares de la misma tela dentro de train y entre train y val.
3. **SSCD (nb 14)**, el detector de referencia:
   - **Modelo:** `sscd_disc_mixup` (Meta; Pizzi et al., CVPR 2022), ResNet50 entrenada con DISC2021, que produce descriptores de 512 dimensiones. Se descargó el 2026-11-29 y su SHA-256 quedó registrado.
   - **Embeddings:** se calcularon para 70 generadas de C (10 por clase), 874 fotos de train, 95 de val y las copias de control.
   - **Comparación:** para cada generada, el coseno máximo frente a las 874 de train.
   - **Calibración del umbral:**
     - negativos de otra categoría → p99 = **0,688** («umbral limpio»);
     - negativos de la misma categoría pero de otra fuente, y val → **0,973** («umbral pesimista», que asume que en val puede haber la misma tela).
   - **Controles positivos:** se tomaron 154 fotos de train y se transformaron (recorte al 60 %, rotación de 10°, color, escala, etc.). Resultados:
     - TPR con el umbral limpio: 97–100 % en todas las transformaciones;
     - rank-1 en la recuperación de la original: 89 %;
     - AUC 1,000 para todos los tipos de copia.
   - **Resultado:**
     - generadas: máximo 0,612 y mediana 0,504;
     - fotos reales de val frente a train: mediana 0,759; el 88,4 % de las fotos de val supera el máximo de las generadas;
     - **0 de 70 generadas por encima de cualquiera de los dos umbrales.**
4. **Subproducto.** El mismo análisis destapó la contaminación de las particiones: 93 pares val–train y τ_SSCD de 0,827 para «misma pieza». Esto llevó a los nb 15–18.
5. **C_v3 (nb 19), E21 (nb 21h) e img2img (nb 24).** Control simplificado por correlación en gris con el p95 de val → train como umbral. Resultado: 0 casos.

### 9.3 Qué se puede afirmar

- Con un detector que **sí** encuentra copias transformadas (97–100 %), ninguna de las 70 imágenes del modelo C analizadas es una copia de train.
- Las imágenes generadas se parecen a train **menos** que fotos reales de otras telas de la misma categoría.
- Con un control más simple, C_v3 tampoco muestra indicios de memorización.

### 9.4 Qué NO se puede afirmar

- Que C_v3 esté libre de memorización según SSCD: **no se ha medido**. Es la tarea pendiente prioritaria en este tema.
- Que **ninguna** imagen posible sea una copia. Con 0/70, una tasa de hasta ~4 % sigue siendo compatible con lo observado.
- Que las imágenes sean «originales» en sentido cultural o artístico. SSCD mide copia de píxeles y estructura, no apropiación de un diseño tradicional.
- Que el umbral sea universal: está calibrado con este conjunto.

### 9.5 img2img: parecerse a una plantilla no es copiar una foto

En la modalidad guiada, las imágenes **deben** parecerse a la plantilla. Con s = 0,80 la correlación media con ella es de 0,59. Esto **no es memorización**, por tres motivos:
1. **Las plantillas son sintéticas.** Las 8 se dibujaron a 128 px en gris (fondo 40, motivo 225) y se escalaron a 512. **No son fotos del conjunto.**
2. **La semejanza es intencional y controlable** con el strength.
3. **El control de memorización frente a train dio 0** para C_v3.

Sí habría un problema si una plantilla se hubiera calcado de una foto concreta de train. La documentación del nb 24 las describe como dibujos esquemáticos de los rasgos de cada categoría. No hay registro de que se calcaran de una foto, aunque tampoco se comprobaron con SSCD frente a train (pendiente menor).

---

## 10. Fidelidad estructural

### 10.1 Figurativas frente a geométricas

Todas las métricas apuntan en la misma dirección:

| Indicador | Figurativas | Geométricas | Fuente |
|---|---|---|---|
| Sensibilidad de C en el test histórico | 92,5 % | 55,0 % | nb 11 |
| Sensibilidad de C en val (v2) | 94,59 % | 67,24 % | nb 11b |
| kNN-HOG de C_v3 | 46,7 % | 25,0 % | nb 21h |
| Revisión visual exploratoria | ruha ≈ 10/10, humanos ≈ 9/10, aves ≈ 6/10 | celosía genérica | nb 19 |

**[Interpretación]** CLIP y SD 1.5 ya conocen «ciervo», «ave» y «figura humana», así que el LoRA solo tiene que enseñarles el estilo. Para las geométricas tiene que aprender **composiciones exactas** («un único rombo central», «columnas de óvalos»), que el texto describe mal y que el recorte central del entrenamiento (64 % del lado, nb 09) rara vez muestra completas.

### 10.2 Correlaciones, prompts y semillas

- **La semilla domina la composición** (nb 20). Con la misma semilla, *turan rua* y *sese weor* comparten disposición, con una correlación geo–geo de unos 0,58–0,64.
- Los prompts estructurales (nb 20) y las captions por imagen (E21) **no** bajaron esa correlación.
- La guía por plantilla la bajó a 0,20–0,31 (nb 24), cerca del valor de las propias plantillas (0,05–0,21).

### 10.3 C_v3 frente a E21

Ver la sección 7.3. En estructura geométrica, E21 no es mejor: la correlación sube de 0,582 a 0,607 y la diversidad sube algo (0,583 → 0,615) sin ganancia de fidelidad demostrada.

### 10.4 Límites de las métricas automáticas

- kNN-HOG y la correlación en gris miden bordes y luminancia, **no** si el motivo es culturalmente correcto. Una celosía cualquiera puede «acertar» *talin*.
- La sensibilidad mide fotos reales, no generadas.
- Ninguna métrica automática sustituye a la evaluación de un experto en ikat.

### 10.5 Observaciones exploratorias frente a evaluación humana ciega

Todas las observaciones visuales de este informe (ruha 10/10, humanos ~9/10, turan rua 5/6 con guía, etc.):
- las hizo **un solo revisor, sin ciego**;
- conocía el modelo y la categoría pedida.

Son **hipótesis** que hay que confirmar. Las plantillas de evaluación ciega existen y están **vacías**:

| Plantilla | Imágenes | Celdas de puntuación rellenas |
|---|---|---|
| `validacion_visual/20261129_160055/evaluacion_visual/plantilla_evaluacion_visual.csv` | 70 | 0 |
| `exp21_evaluacion_ciega/20261202_222327/plantilla_evaluacion_ciega.csv` | 140 | 0 |
| `exp21_analisis/20261202_213821/evaluacion_visual/plantilla_por_imagen.csv` | 140 | 0 |
| `img2img_plantillas/20261202_225046/evaluacion_visual/plantilla_evaluacion_guiada.csv` | 240 | 0 |
| `diagnostico_prompts_estructurales/20261202_115539/evaluacion_visual/plantilla_por_imagen.csv` | 105 | 0 |

---

## 11. Experimento 24: img2img guiado por plantillas

### 11.1 Motivación

Tras los nb 20 y 21 quedó claro que **el texto no basta** para fijar la estructura geométrica. Se buscó una forma de darle al modelo la composición sin reentrenar y sin descargar nada. ControlNet requería descargar entre 0,7 y 1,4 GB. La opción elegida fue img2img (SDEdit) partiendo de una plantilla esquemática.

### 11.2 Diseño

- **Plantillas:**
  - 8 imágenes, dos variantes (A y B) para cada una de las 4 categorías geométricas;
  - dibujadas en gris a 128 px (fondo 40, motivo 225) y escaladas a 512;
  - un SHA-256 por plantilla en `tablas/plantillas.csv`.
- **No hay plantillas para las figurativas**, porque no las necesitan.
- **Procedimiento:**
  1. latente de la plantilla = `latent_dist.mean × factor`;
  2. `add_noise` con el ruido de la semilla en el *timestep* inicial;
  3. ejecución de los últimos ⌊30·s⌋ pasos de DPM-Solver++ con CFG 7,5 y el prompt de clase de C_v3 (P_A).
- **Conjunto:** 252 imágenes:
  - 120 guiadas con C_v3 (8 plantillas × 5 strengths × 3 semillas);
  - 120 de control sin LoRA, con el mismo diseño;
  - 12 libres de C_v3 como referencia.

### 11.3 Resultados

[Medido, `resultados/img2img_plantillas/20261202_225046/INFORME.md`]

| Strength | Pasos | Corr. con la plantilla | Casi-copias | Púrpura | Diversidad | kNN-HOG |
|---|---|---|---|---|---|---|
| 0,25 | 7 | 0,99 | 24/24 | 0 % | 0,01 | 38 % |
| 0,45 | 13 | 0,98 | 24/24 | 0 % | 0,04 | 33 % |
| 0,65 | 19 | 0,89 | 8/24 | 0,2 % | 0,19 | 42 % |
| **0,80** | **24** | **0,59** | **0/24** | **3,3 %** | **0,59** | **42 %** |
| 0,90 | 27 | 0,32 | 0 | 7,5 % | 0,86 | 42 % |
| Libre C_v3 | 30 | — | — | 38,4 % | 0,99 | 25 % |

- Control sin LoRA con s = 0,80: correlación con la plantilla de 0,83. Sin LoRA, el modelo se limita a «limpiar» la plantilla; con LoRA, la reinterpreta como tejido.
- Correlación entre categorías: 0,20–0,31 en la guiada frente a 0,59 en la libre.
- Memorización: 0 para C_v3; 2 falsos positivos en el control sin LoRA.

**Observación visual exploratoria** con s = 0,80:
- *turan rua*: la estructura se mantiene en 5 de 6;
- *sese weor*: 5 de 6;
- *laa waler*: óvalos en 3–4 de 6;
- *talin*: 6 de 6.

### 11.4 Interpretación

- **El rango útil es s ≈ 0,70–0,85:**
  - por debajo, la salida es la plantilla con otro color (casi-copias, diversidad ≈ 0);
  - por encima, la plantilla se pierde y vuelve el púrpura.
- Con s = 0,80 se reúnen tres cosas: la estructura de la plantilla, un color cercano al real (3,3 % de púrpura frente a 4–6 % en las fotos) y diversidad entre semillas.
- **El mérito estructural es de la plantilla, no del modelo.** La modalidad guiada no demuestra que C_v3 «sepa» dibujar un *turan rua*. Demuestra que sabe convertir un esquema en tejido con el estilo aprendido.
- El kNN-HOG del 42 % en la guiada **no** es comparable con el 25 % de la libre (sección 7.2, punto 6).

### 11.5 Limitaciones

- Solo hay 8 plantillas, diseñadas a mano. Su fidelidad a los motivos reales no la ha evaluado un experto.
- Se usaron 3 semillas por combinación.
- La evaluación humana de las 240 imágenes guiadas está **vacía**.
- La plantilla limita la creatividad: la composición la decide quien la dibuja.

### 11.6 Decisión

La modalidad guiada con s = 0,80 se integró en Kantu Textiles para las cuatro categorías geométricas. Las figurativas siguen en modalidad libre.

---

## 12. Métricas NO calculadas

Ninguna de las métricas siguientes tiene un valor en el proyecto. **No deben citarse cifras para ellas.**

| Métrica | Para qué sirve | ¿Aplica aquí? | Protocolo necesario |
|---|---|---|---|
| **Accuracy** | Proporción de aciertos de un clasificador | Solo si se entrena un **clasificador independiente** de las 7 clases con fotos reales, separado por pieza, y se aplica a las generadas. La sensibilidad (8.2) **no** es accuracy | 1) Entrenar un clasificador (p. ej. un ResNet afinado) con train v3.1. 2) Validarlo con fotos reales de piezas no vistas (accuracy real ≫ azar). 3) Clasificar ≥ 50 generadas por clase. 4) Informar del IC por bootstrap |
| **Precision / Recall** (por clase) | Precisión: de las clasificadas como X, cuántas lo son. Recall: de las pedidas como X, cuántas se reconocen | Igual que accuracy | Matriz de confusión del clasificador independiente |
| **F1 / Macro-F1** | Media armónica de precisión y recall; Macro-F1 promedia las clases sin ponderar | Igual que accuracy. Macro-F1 es útil por el desequilibrio figurativas/geométricas | Igual que accuracy |
| **Precision / Recall generativos** (Kynkäänniemi et al., 2019) | Fidelidad frente a cobertura de la distribución | Útil, pero inestable con menos de 1000 muestras | Embeddings (p. ej. DINOv2 o Inception), k-NN en las variedades real y generada |
| **FID** (Heusel et al., 2017) | Distancia entre distribuciones de rasgos Inception, real frente a generada | Con unas 800 fotos reales está **muy sesgado**; además requiere descargar InceptionV3 | ≥ 1000 generadas por modelo, fotos de train o val como referencia, FID por clase con cautela; mejor KID |
| **KID** (Bińkowski et al., 2018) | Como FID pero insesgado; sirve con pocas muestras | **Es la mejor opción** de este tipo para este tamaño de datos | Kernel polinómico sobre rasgos Inception, con subconjuntos y desviación típica |
| **CLIPScore** (Hessel et al., 2021) | Coseno entre la imagen y el texto en CLIP | Limitado: CLIP no conoce los motivos sikka, aunque sí las descripciones | CLIP de imagen (requiere descargarlo; aquí solo está el codificador de texto). Calcularlo con las descripciones |
| **LPIPS** (Zhang et al., 2018) | Distancia perceptual entre imágenes | Útil para la diversidad y para la distancia a la plantilla | Requiere descargar los pesos de VGG/AlexNet |
| **SSIM** (Wang et al., 2004) | Semejanza estructural entre pares | Se usó **solo como detector de copia** en el nb 13, que no fue fiable. No se calculó como métrica de calidad | Pares generada–plantilla o generada–vecino real |
| **Evaluación humana** | Fidelidad percibida, aspecto textil, calidad | **La más importante** | Rellenar las plantillas ciegas: ≥ 3 evaluadores, escalas de 1 a 5, acuerdo entre evaluadores (α de Krippendorff), idealmente con un conocedor del ikat |

---

## 13. Resultados globales

### 13.1 Resultados favorables

1. **Viabilidad técnica:** entrenamiento de 33 min y unos 3,5 s por imagen en una GPU de 8 GB.
2. **Condicionamiento:** con descripciones visuales, la sensibilidad sube del nivel de azar (16,8 %) a 58,7 % en una validación sin fugas conocidas.
3. **Figurativas:** reconocibles en la revisión exploratoria (ruha, humanos) y con el kNN-HOG más alto.
4. **Ausencia de memorización** con un detector validado (C) y con un control simplificado (C_v3).
5. **Modalidad guiada:** resuelve la estructura de las geométricas y el sesgo de color.
6. **Integración reproducible:** la API reproduce exactamente las referencias de los notebooks.

### 13.2 Resultados desfavorables (no se ocultan)

1. **Geométricas en modalidad libre:** estructura genérica (kNN-HOG del 25 %, cerca del azar de 14,3 %), parecida entre categorías y con un **32–38 % de púrpura** frente a un 4–6 % real.
2. **Dos intentos fallidos** de corregirlo con texto (nb 20, E21).
3. **D (tokens) y E21 no superaron** a su línea base.
4. **Validación pequeña:** 22 piezas, una de ellas sola para talin. La evaluación más grande, la del nb 11, quedó **invalidada** por contaminación.
5. **Las aves** (burung) aciertan solo la mitad de las veces aproximadamente; en el test histórico su kNN-HOG fue del 20 %.
6. **Sin evaluación humana** y sin métricas estándar (FID, KID, CLIPScore).
7. **Dos notebooks incompletos** (00 e informe_dataset) y varias ejecuciones fallidas en las etapas 18, 19 y 20.

---

## 14. Integración en Kantu Textiles

### 14.1 Arquitectura

```
Navegador ──HTTPS──> Vercel (frontend estático: HTML/CSS/JS, sin modelo)
    │
    └──HTTPS (KANTU_API_URL)──> [túnel temporal] ──> FastAPI en WSL (127.0.0.1:8000)
                                                       └─ Motor SD1.5+LoRA C_v3 en la GPU local
```

- **Vercel solo sirve el frontend.** El modelo **no** está ni se ejecuta en Vercel.
  - El build (`scripts/construir_frontend.py`) copia `frontend/` a `dist/` y escribe `dist/js/config.js` con la URL de la API tomada de la variable `KANTU_API_URL`.
  - Si esa variable no existe, la web muestra «Servicio de generación no disponible».
- **El backend es FastAPI** y corre en WSL, en la GPU del portátil.
  - Carga el motor una vez.
  - Una única inferencia a la vez (`TurnosGPU`): como mucho 2 peticiones en espera y 60 s de espera. Si se superan, responde 503 «ocupado» con `Retry-After: 5`.
- **Registro de modelos** (`backend/modelos.json` + `modelos/registro.py`): permite cambiar de modelo con `KANTU_MODELO_ACTIVO` sin tocar la API ni el frontend.
- **Coherencia de prompts:** al arrancar se compara `prompts.json` del adaptador con `categorias.json`; si no coinciden, el estado pasa a «error».
- **Plantillas:** se verifica el SHA-256 de cada una al arrancar y se sirven por ID, sin exponer rutas de disco.

### 14.2 Endpoints (`/api/v1`)

| Método | Ruta | Función |
|---|---|---|
| GET | `/salud` | Estado (cargando / listo / error), modo, GPU, modelo activo, si requiere clave |
| GET | `/modelo` | id, nombre, versión, capacidades, parámetros validados y rangos (sin rutas) |
| GET | `/categorias` | 7 categorías con tipo, modalidades y plantillas |
| GET | `/plantillas`, `/plantillas/{id}.png` | Listado e imagen de las plantillas |
| POST | `/generaciones/libre` | `{categoria, semilla?, pasos?, cfg?}` → generación (201) |
| POST | `/generaciones/guiada` | `{categoria, plantilla, semilla?, strength?, pasos?, cfg?}` → generación (201) |
| GET | `/generaciones/{id}` | Metadatos de una generación |
| GET/POST/DELETE | `/disenos[/{id}]` | «Mis diseños», separados por navegador |

Las rutas antiguas `/api/*` se mantienen como alias deprecados. La documentación OpenAPI solo se publica en modo local.

### 14.3 Frontend

- Modalidad «Libre» / «Guiada por plantilla». La guiada está desactivada para las figurativas.
- Semilla, opciones avanzadas e insignia «parámetros no validados».
- Tandas secuenciales de hasta 16 imágenes, con tiempo de espera por imagen, reintentos ante 503, botón «Detener» y «Reintentar fallidas».

### 14.4 Seguridad (prototipo)

- **Clave de acceso** en la cabecera `X-Kantu-Clave`.
  - La introduce cada usuario; no se guarda en el código, el build ni las variables de Vercel.
  - Límite de intentos fallidos por IP.
- **CORS** restringido al dominio de Vercel. CORS **no** es autenticación.
- **Límite de peticiones** por IP.
- **«Mis diseños»** separados por un identificador aleatorio por navegador (se guarda su hash). Es una separación, no una autenticación.
- El backend escucha solo en 127.0.0.1. La exposición pública se hizo **solo** mediante un túnel temporal para la demostración.

### 14.5 Pruebas

Las pruebas y medidas están en la sección 6.33:
- 81 pruebas y 1 prueba con GPU;
- reproducibilidad;
- concurrencia;
- flujo desde Vercel;
- 24/25 comprobaciones de seguridad.

### 14.6 Estado al cierre (2026-12-04)

- Backend y túnel **detenidos**.
- El sitio en Vercel sigue publicado con `KANTU_API_URL` apuntando a la URL del túnel ya caducado, así que la web mostrará el servicio como no disponible.
  - **Acción recomendada:** eliminar `KANTU_API_URL` en el entorno de producción de Vercel y volver a desplegar. Así la web indicará expresamente «no configurado».
- **No es una configuración de producción.** Faltan:
  - autenticación real por usuario;
  - un host con GPU estable y HTTPS propio;
  - cuotas.

La migración a un servicio con GPU (p. ej. Modal) está documentada en `docs/INTEGRACION_MODELO.md`, pero no implementada.

---

## 15. Limitaciones

### 15.1 De los datos

- El conjunto es pequeño: 804 fotos de entrenamiento y 230 piezas.
- Validación de 22 piezas; talin con 1.
- La resolución declarada (224 px) no coincide con la leída (244 px).
- Los motivos son indonesios y la aplicación tiene identidad andina.

### 15.2 De la evaluación

- El test histórico está contaminado y ya se usó.
- No hay evaluación humana.
- Las métricas automáticas se calcularon con pocas muestras (10 por clase).
- SSCD no se aplicó a C_v3.
- No se calcularon FID, KID ni CLIPScore.

### 15.3 Del modelo

- Las estructuras geométricas en modalidad libre son débiles.
- Hay un sesgo púrpura.
- El VAE limita el detalle fino.
- No se exploraron los rangos de LoRA, el número de actualizaciones (E23) ni el muestreo por pieza (E22).

### 15.4 De la documentación

- Las captions de E21 no están verificadas.
- Las revisiones visuales las hizo un único revisor, sin ciego.
- Dos notebooks están incompletos.
- No hay notebook ejecutado del nb 03.
- La app Gradio antigua sigue cargando el modelo C.

### 15.5 De la integración

- Una sola GPU y una inferencia a la vez.
- Depende del portátil personal.
- La demostración usó un túnel temporal con URL variable.

---

## 16. Conclusiones basadas en la evidencia

1. **Afinar SD 1.5 DPO con LoRA r8 es viable** en una GPU de consumo de 8 GB: unos 33 min por modelo y 3–4 s por imagen (nb 19, integración).
2. **El nombre del motivo no condiciona; la descripción visual sí.** La sensibilidad pasa del 27,4 % (B, nombres) al 77,9 % (C, descripciones) en v2, y es del 58,7 % en la validación limpia v3.1 (nb 06, 07, 19).
3. **La partición por pieza física era imprescindible.** Sin ella, el 46 % del test y una parte de val eran telas vistas en el entrenamiento (nb 14, 15b). Las cifras previas a v3.1 deben leerse como históricas.
4. **El modelo aprende bien los motivos figurativos y mal las composiciones geométricas** en modalidad libre (nb 11, 19, 21h).
5. **Describir mejor con texto no corrige la estructura geométrica** (nb 20, E21).
6. **Una plantilla esquemática con img2img (s ≈ 0,80) sí la corrige** y elimina el sesgo de color (nb 24). El mérito estructural es de la plantilla.
7. **No hay evidencia de memorización:** 0/70 con SSCD validado en C; 0 en el control simplificado de C_v3.
8. **C_v3 es la línea base adecuada.** Ni D ni E21 la superan de forma distinguible del ruido.
9. **La calidad percibida está sin medir.** Hasta que se haga la evaluación humana ciega, las afirmaciones de calidad visual son exploratorias.

---

## 17. Recomendaciones

### 17.1 Basadas en la evidencia (prioridad alta)

1. **Rellenar las evaluaciones humanas ciegas** que ya están preparadas: 140 imágenes de E21 frente a C_v3 y 240 guiadas. Al menos 3 evaluadores, idealmente uno conocedor del ikat. Calcular el acuerdo entre evaluadores.
2. **Repetir SSCD (nb 14) sobre C_v3** y sobre la modalidad guiada, y verificar con SSCD que las plantillas no se parecen a ninguna foto de train.
3. **Mantener la modalidad guiada (s = 0,80) para las geométricas** en la aplicación, con la marca de parámetros validados.
4. **Retirar `KANTU_API_URL` de Vercel** mientras no haya backend, y volver a desplegar.
5. **Actualizar la app Gradio antigua a C_v3**, o marcarla como histórica.
6. **Corregir y documentar la discrepancia 224/244 px** con la ficha del conjunto.

### 17.2 Hipótesis por probar (prioridad media, sin garantía)

1. **E22 (muestreo por pieza, α = 0,5).** Podría mejorar talin y las geométricas al reducir el peso de PZ0133. Es barato (unos 35 min).
2. **Clasificador independiente** para medir accuracy, Macro-F1 y la matriz de confusión de las generadas (sección 12).
3. **KID** como métrica de distribución, por ser adecuada para pocas muestras (requiere descargar InceptionV3; pedir autorización).
4. **Más plantillas**, también figurativas para composiciones concretas, diseñadas con un experto.
5. **ControlNet** (bordes o líneas) como alternativa a img2img. Requiere descargar entre 0,7 y 1,4 GB.
6. **E23 (más actualizaciones):** la probabilidad de éxito estimada es baja.
7. **Ampliar la validación** con nuevas piezas físicas, no fotos nuevas de las mismas telas.

---

## Referencias

**Conjunto de datos y modelos usados (con enlaces documentados en el proyecto)**
- Reja, I. D., Rokhman, N. y Sihabuddin, A. (2026). *Motif-Sikka-ROI* (versión 2). Mendeley Data. https://doi.org/10.17632/rbsg4gwp6d.2 (CC BY 4.0).
- Pizzi, E., Roy, S. D., Ravindra, S. N., Goyal, P. y Douze, M. (2022). A Self-Supervised Descriptor for Image Copy Detection. *CVPR 2022*. arXiv:2202.10261. Pesos: github.com/facebookresearch/sscd-copy-detection.
- Modelos de Hugging Face: `stable-diffusion-v1-5/stable-diffusion-v1-5` y `mhdang/dpo-sd1.5-text2image-v1`, con las revisiones de la sección 5.1.

**Literatura general de los conceptos explicados.** Son referencias estándar del área; revisar el formato antes de citarlas en un trabajo final.
- Ho, J., Jain, A. y Abbeel, P. (2020). Denoising Diffusion Probabilistic Models. *NeurIPS*.
- Rombach, R., Blattmann, A., Lorenz, D., Esser, P. y Ommer, B. (2022). High-Resolution Image Synthesis with Latent Diffusion Models. *CVPR*.
- Wallace, B. et al. (2024). Diffusion Model Alignment Using Direct Preference Optimization. *CVPR*.
- Hu, E. J. et al. (2021). LoRA: Low-Rank Adaptation of Large Language Models. arXiv:2106.09685.
- Dettmers, T., Pagnoni, A., Holtzman, A. y Zettlemoyer, L. (2023). QLoRA: Efficient Finetuning of Quantized LLMs. *NeurIPS*.
- Radford, A. et al. (2021). Learning Transferable Visual Models From Natural Language Supervision. *ICML*.
- Ho, J. y Salimans, T. (2022). Classifier-Free Diffusion Guidance. arXiv:2207.12598.
- Lu, C. et al. (2022). DPM-Solver++: Fast Solver for Guided Sampling of Diffusion Probabilistic Models. arXiv:2211.01095.
- Meng, C. et al. (2022). SDEdit: Guided Image Synthesis and Editing with Stochastic Differential Equations. *ICLR*.
- Dalal, N. y Triggs, B. (2005). Histograms of Oriented Gradients for Human Detection. *CVPR*.
- Carlini, N. et al. (2023). Extracting Training Data from Diffusion Models. *USENIX Security*.
- Somepalli, G. et al. (2023). Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models. *CVPR*.
- Heusel, M. et al. (2017). GANs Trained by a Two Time-Scale Update Rule Converge to a Local Nash Equilibrium. *NeurIPS* (FID).
- Bińkowski, M. et al. (2018). Demystifying MMD GANs. *ICLR* (KID).
- Hessel, J. et al. (2021). CLIPScore: A Reference-free Evaluation Metric for Image Captioning. *EMNLP*.
- Zhang, R. et al. (2018). The Unreasonable Effectiveness of Deep Features as a Perceptual Metric. *CVPR* (LPIPS).
- Wang, Z. et al. (2004). Image Quality Assessment: From Error Visibility to Structural Similarity. *IEEE TIP* (SSIM).
- Kynkäänniemi, T. et al. (2019). Improved Precision and Recall Metric for Assessing Generative Models. *NeurIPS*.
