# Captions estructurales del experimento 21

Fuentes editables de los captions de train v3.1 de las 4 categorías geométricas. Las figurativas conservan la descripción de C_v3. **Ninguna versión ha sido verificada por una persona.** Las propuestas de IA (ChatGPT) tampoco son verificación humana.

| versión | archivos | origen | resultados |
|---|---|---|---|
| v1 | `anotacion_estructural_v1.csv`, `vocabulario_estructural_v1.json` | Claude, hojas de contacto del nb 21a | nb 21b · `resultados/captions_estructurales/20261202_121830/` |
| v2 | `anotacion_estructural_v2.csv`, `vocabulario_estructural_v2.json`, `calidad_baja_confianza_v2.csv`, `cambios_v1_a_v2.csv` | Claude, revisión dirigida del nb 21c (miniaturas ampliadas) | nb 21d · `resultados/captions_estructurales_v2/20261202_123156/` |
| **v4-provisional** (vigente) | `anotacion_estructural_v4.csv`, `vocabulario_estructural_v4.json`, `cambios_v3_a_v4.csv` | v3 + criterios K1–K5 del usuario: K1 como regla; K2, K3 y K5 como decisiones de Claude tras revisión visual; columnas `estado_v4` y `origen_cambio_v4` | nb 21f · `resultados/captions_estructurales_v4/20261202_191541/` (CSV SHA `872946d3…`) |
| v3-provisional | `anotacion_estructural_v3.csv`, `vocabulario_estructural_v3.json`, `cambios_v2_a_v3.csv`, `aplicacion_revision_v3.csv`; entrada: `propuesta_revision_captions_R001_R105.csv` (SHA `eec34534…`) | v2 + reglas acordadas con el usuario (decisiones 2 y 3) + propuestas de IA (ChatGPT) **sin confirmar** | nb 21e · `resultados/captions_estructurales_v3/20261202_181407/` (CSV SHA `2ac4a4a1…`) |

**v3-provisional:**
- columnas de trazabilidad `origen_v3`, `estado_v3` (`sin_cambio` | `regla_acordada` | `propuesta_ia_pendiente` | `dudoso_pendiente`), `id_revision_v3`, `cambio_v3` y `verificado_humano` (= `no` en todas);
- se retiran del vocabulario `BAJO_CONTRASTE` y `DESENFOCADO`;
- los subtipos nuevos llevan su `id_revision` y su origen;
- la confirmación pendiente está en `…/20261202_181407/confirmacion_usuario/` (18 filas y decisiones de criterio K1–K6).

**Novedades de la v2:**
- columnas `incertidumbre`, `cambio_v2` y `revisado_claude_v2`;
- subtipos generales (`*_GENERAL`, `LW_DETALLE_CERCA`) para cuando el detalle no se identifica con seguridad;
- la clasificación de las 29 imágenes de baja confianza.

## Revisión humana

- **Material:** `…/captions_estructurales_v2/20261202_123156/revision_usuario/` (plantilla CSV, mosaicos e instrucciones).
- **Columnas:** las del usuario (`usuario_*`) están vacías; las de Claude llevan el prefijo `claude_`.

## Cómo crear una versión nueva

1. Copia los archivos de la última versión a `*_v4`. No modifiques las versiones anteriores.
2. Aplica las correcciones.
3. Genera un notebook de integración nuevo como el 21e, apuntando a la nueva versión.
4. El SHA del nuevo CSV de captions debe pasarse al notebook de entrenamiento con `MOTIF21_CAPTIONS` y `MOTIF21_CAPTIONS_SHA`.

## Restricciones

- Solo piezas e imágenes de train v3.1.
- Sin colores.
- Menos de 77 tokens CLIP.
- Las 804 imágenes permanecen en el entrenamiento; las exclusiones solo se recomiendan.
