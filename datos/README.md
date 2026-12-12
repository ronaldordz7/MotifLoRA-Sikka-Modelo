# Datos

Las imágenes **no se incluyen** en este repositorio. Aquí solo están los metadatos necesarios para reproducir la partición.

## Dataset
- **Motif-Sikka v2**, carpeta `baseline-180 seimbang`, con 24 clases de motivos de ikat de Sikka. Exportado desde Roboflow.
- Estructura que esperan los notebooks:

  ```
  Motif-Sikka_v2/baseline-180 seimbang/<clase>/<imagen>.jpg
  ```

- En los manifiestos, las rutas son las del entorno original (`/home/ronaldo/proyectos/ModelosGenerativos/Motif-Sikka_v2/...`). Para usarlas en otra máquina, sustituye ese prefijo; cada imagen se identifica también por su `sha256`.

## Archivos

| Archivo | Descripción |
|---|---|
| `particion/PARTICION_CONGELADA_v3_1.json` | Partición congelada v3.1: train 804 y val 75; SHA-256 del manifiesto |
| `particion/manifiesto_piloto_v3_1.csv` | Una fila por imagen: clase, pieza física (`pieza_id`), grupo de Roboflow, partición v3.1 y hash |
| `particion/particiones_sikka.csv`, `distribucion_*.csv`, `class_to_idx.json` | Partición inicial (notebook 01) y mapeo de clases |
| `captions_exp21/` | Anotación estructural y captions por imagen (v1–v5) del experimento 21. Aparecen como `verificado_humano = no`: son captions propuestos y revisados, no verificados de forma independiente |

La partición agrupa las imágenes **por pieza física de tejido**, de modo que las variantes de una misma pieza no quedan repartidas entre train y validación. El test histórico se reserva: ya se usó una vez, en el notebook 11.
