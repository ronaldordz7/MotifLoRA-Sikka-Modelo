# MotifLoRA-Sikka — Generador de Motivos Textiles

Aplicación local (Gradio) que genera motivos de tejido ikat de Sikka de 512 × 512 con el **modelo C**: U-Net Diffusion-DPO más el LoRA del notebook 07 (`lora/piloto_prompts_descriptivos/20261127_144344/mejor`).

## Iniciar desde VS Code

**Terminal de VS Code en PowerShell (Windows):**
```powershell
wsl -d Ubuntu-24.04 --cd /home/ronaldo/proyectos/ModelosGenerativos -- .venv/bin/python app/motiflora_app.py
```

**Terminal de WSL (bash):**
```bash
cd /home/ronaldo/proyectos/ModelosGenerativos
.venv/bin/python app/motiflora_app.py
```

Espera a que aparezca `Running on local URL: http://127.0.0.1:7860`. El modelo tarda unos 15 s en cargar, una sola vez. Después abre **http://127.0.0.1:7860** en el navegador de Windows. Para detener la aplicación, pulsa `Ctrl+C` en la terminal.

- La aplicación solo escucha en `127.0.0.1`: no usa `share` ni es accesible desde la red.
- Para usar otro puerto: `MOTIF_PUERTO=7861 .venv/bin/python app/motiflora_app.py`.
- Para hacer una autocomprobación sin interfaz: `.venv/bin/python app/motiflora_app.py --prueba`. Comprueba que la semilla 1000 reproduce la imagen del notebook 07.

## Uso
1. Elige una de las 7 categorías. Se muestran su descripción y el prompt exacto de entrenamiento.
2. Escribe una semilla o marca **Semilla aleatoria**.
3. Pulsa **Generar 512 × 512**. Tarda unos 3,5 s en la RTX 5060.
4. Pulsa **Guardar imagen y parámetros**. Se crea un PNG, con los parámetros incrustados, y un `.json` en `/home/ronaldo/modelos/generativos/resultados/demo_app/<fecha>/`.
5. En **Modelo utilizado** se ven el adaptador, su SHA-256, el muestreo y las métricas del notebook 11.

El protocolo es fijo (DPMSolver++, 30 pasos, CFG 7,5) y es el mismo que el de la evaluación. Una misma semilla da la misma imagen que en los notebooks 07 y 11.

---

# Evaluación visual del modelo C (`evaluacion_visual_app.py`)

Herramienta local, sin GPU, para que una persona evalúe las 70 imágenes de C (notebook 11b, RUN `20261129_160055`).

```powershell
wsl -d Ubuntu-24.04 --cd /home/ronaldo/proyectos/ModelosGenerativos -- .venv/bin/python app/evaluacion_visual_app.py
```
Abre **http://127.0.0.1:7861** en el navegador. La aplicación tiene cuatro pestañas:

- **Evaluar**: escribe tu nombre y pulsa «Empezar». Las imágenes aparecen en orden aleatorio (fijo), con las referencias reales al lado. Cada imagen se guarda al pulsar «Guardar y siguiente».
- **Galería**: muestra las 10 generadas y las 4 referencias reales de cada categoría (clic para ampliar).
- **Resumen**: calcula promedios, tasas y n por categoría y guarda un CSV.
- **Rúbrica**: explica qué significa cada puntuación.

Las respuestas se guardan en `…/validacion_visual/20261129_160055/evaluacion_visual/respuestas_<evaluador>.csv`, con separador `;`, y se pueden abrir en Excel. La plantilla original no se modifica. Puedes cerrar la aplicación y continuar más tarde: «Empezar» te lleva a la primera imagen pendiente.
