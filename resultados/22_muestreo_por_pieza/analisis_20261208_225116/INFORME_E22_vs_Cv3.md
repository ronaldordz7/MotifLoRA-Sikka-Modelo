# E22 (muestreo equilibrado por pieza, α = 0,5) frente a C_v3 · informe final

**Veredicto: mejora parcial, débil y no demostrada.** E22 no empeora a C_v3 en nada importante, pero sus ganancias son pequeñas y se concentran en una sola clase (talin). No justifica sustituir a C_v3.

## Ejecuciones (todas registradas)

| fase | RUN_ID | resultado |
|---|---|---|
| B · validación | `exp22_muestreo_pieza/20261208_204216_validacion` | 24/24 celdas; reproducción del augmentation fiel |
| C1 · equivalencia con C_v3 (calendario C_v3, 55 act.) | `20261208_205159_equivalencia_cv3` | pérdidas = C_v3: Δ act. 1 = 0; Δ rel. máx 0,031 % |
| C2 · equivalencia E22 (1.º y 2.º intento) | `20261208_205159_equivalencia_e22`, `20261208_211045_equivalencia_e22` | **INCOMPLETO** por falsos negativos de mi comparación (tipos de pandas); explicado en `NOTA_FALSO_NEGATIVO.md` |
| C2 · equivalencia E22 (definitiva) | `20261208_212034_equivalencia_e22` | 220/220 estados del RNG y 12/12 columnas de parámetros idénticos |
| D · E22 completo | `20261208_212933` · LoRA `lora/exp22_muestreo_pieza/20261208_212933/mejor` (paso 600) | vuelve a verificar las dos referencias (todo idéntico) y las pérdidas de los 220 primeros micro-pasos (Δ rel. máx 0,033 %) |
| E · análisis | `exp22_analisis/20261208_225116` (nb 22h) | criterios K1–K6 fijados antes de ver los resultados |

**Control de la aleatoriedad:**
- ruido, timesteps, muestreo del VAE y parámetros de augmentation (giro, recorte, color) son idénticos micro-paso a micro-paso entre C_v3 y E22. La única diferencia es la foto (217/220 distintas en los primeros 220 micro-pasos);
- la generación de muestras es reproducible: `A_upstream` y `C_original`, 140/140 imágenes idénticas píxel a píxel entre las dos ejecuciones.

## Métricas (C_v3 → E22)

| criterio | C_v3 | E22 | ¿cumple? | lectura |
|---|---|---|---|---|
| K1 ε-MSE val (orientativo) | 0,16507 | 0,16513 (+0,036 %) | sí | sin cambio: IC 95 % por pieza [−0,00004, +0,00014] incluye 0; E22 gana en 31/75 imágenes |
| K2 kNN-HOG talin + turan_rua | 25 % | 35 % | sí (justo en el umbral) | todo viene de talin, 50 → 70 % (+2 imágenes); turan_rua 0 → 0 % |
| corr. geo-geo (misma semilla) | 0,582 | 0,527 | — | algo más de diferenciación entre las 4 geométricas |
| K3 % acierto por imagen | 58,7 % | 60,0 % | sí | turan_rua 15,4 → 38,5 %; talin 87,5 → 75 %; sese 33 → 25 % |
| K4 diversidad HOG geo | 0,583 | 0,624 | **no** | la diversidad sube, pero la cuota de vecinos SSCD en PZ0133 (talin) pasa de 2/10 a 3/10 (1 imagen); turan_rua PZ0163: 1/10 → 1/10 |
| K5 SSCD mediana (originalidad) | 0,504 | 0,470 | sí | 0 muestras ≥ τ 0,827 en los dos; referencia val real 0,578 |
| fotos que E22 ve ≥ 6 veces (10 fotos) | SSCD máx 0,511 | 0,452 | — | **sin indicios de memorización** de las fotos sobreexpuestas por E22 |
| K6 kNN-HOG clases de control | 38 % | 30 % | sí (tolerancia −10 pp) | laa_waler 40 → 20 %; ruha 30 → 10 %; sese 10 → 0 %; manu 80 → 90 % |
| % púrpura geométricas (real ≈ 6 %) | ≈ 32 % | ≈ 27 % | — | el sesgo de color baja algo, pero sigue lejos de las fotos reales |
| memorización (corr. de gris) | máx 0,206 | 0,217 | — | ninguna muestra supera el p95 de val (0,295) |

## Cambios por categoría (revisión visual de Claude, no humana)
- **medeng_talin:** E22 genera retículas de rombos más regulares y limpias (semillas 1001, 1004, 1007, 1009). Es la única mejora visible. Ninguno de los dos modelos produce las rosetas o flores de las fotos reales.
- **medeng_turan_rua:** sin cambio estructural. Ninguno genera el rombo central característico. E22 da algún medallón más centrado (s1008), pero es anecdótico. El mejor acierto del condicionamiento (+23 pp) no se ve en las imágenes.
- **medeng_laa_waler / sese_weor:** visualmente equivalentes. El kNN de laa_waler baja 2 imágenes, sin un patrón visual claro.
- **Figurativas:**
  - burung y manu_ata_bian: sin cambios relevantes;
  - **ruha:** los ciervos de E22 salen algo más pequeños o fragmentados en 3–4 semillas (coherente con el kNN, que baja de 30 a 10 %). Es una regresión leve.
- **Diferenciación entre geométricas:** en E22, una misma semilla produce composiciones algo más distintas entre clases, pero la semilla sigue dominando la composición en la mayoría de columnas, igual que en C_v3.
- **Subtipos v5** (vecino SSCD de la misma clase): talin pasa a parecerse algo más a TL_RETICULA (20 → 30 %); turan_rua pasa a parecerse algo más a TR_DOS_ROMBOS (20 → 40 %). Con 10 muestras, ninguno de los dos cambios es significativo.

## Por qué «mejora parcial» y no «demostrada»
1. K2 se cumple exactamente en el umbral (+10 pp = 2 imágenes de talin) y no hay mejora en turan_rua, la otra clase objetivo.
2. K4 no se cumple, aunque por una sola imagen.
3. Las clases de control pierden 8 pp de media (dentro de la tolerancia), con una regresión visual leve en ruha.
4. La ε-MSE es indistinguible.
5. **El factor decisivo: 10 imágenes por clase.** Cada imagen vale 10 pp, así que todas las diferencias de kNN están dentro del ruido de muestreo. Haría falta más semillas, o la evaluación humana ciega, para confirmarlas.

## Limitaciones
- Una sola semilla de entrenamiento por modelo: no se mide la variabilidad entre entrenamientos.
- kNN-HOG, SSCD y la corr. de gris son indicadores indirectos. La revisión visual es de IA, no humana. Las plantillas ciegas están en `evaluacion_visual/`, vacías.
- La sensibilidad al condicionamiento se mide en val con 75 imágenes y 22 piezas.
- Nombres: en el nb 22, «C_descriptivo» = E22 (prefijo heredado del 19).
- No se ha usado el test reservado. Ni el dataset v3.1 ni C_v3 se han modificado. E22 **no** se ha integrado en Kantu Textiles.

## Recomendación
- Mantener C_v3 como modelo principal.
- Si se quiere decidir sobre E22, el siguiente paso barato es completar la **evaluación humana ciega** (140 imágenes ya preparadas). Opcionalmente, generar 30–50 semillas más por clase con los dos LoRA (sin entrenar).
- El muestreo por pieza no ataca el problema principal: la estructura de turan_rua y laa_waler, y el sesgo de color.
