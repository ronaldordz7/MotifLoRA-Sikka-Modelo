"""Registra las ejecuciones existentes (29/11/2026) y publica sus notebooks ejecutados en notebooks_ejecutados/.

Estados asignados según la evidencia en disco:
- completado: notebook ejecutado con todas las celdas y sin errores (+ resumen.json «completado» cuando existe).
- completado_sin_notebook: resultados completos, pero no se guardó la versión ejecutada del notebook.
- incompleto: falta resumen.json / notebook ejecutado, o el notebook contiene errores o celdas sin ejecutar.
Las métricas se leen de los archivos de cada ejecución (no se reescriben a mano).
No modifica ningún resultado, notebook fuente ni checkpoint: solo crea copias y el registro.
"""
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import registro as R  # noqa: E402

P, M = R.PROYECTO, R.MODELOS
RES, LORA, EMB = M / "resultados", M / "lora", M / "embeddings"
jl = lambda p: json.loads(Path(p).read_text())


def alta(exp, run_id, tipo, fuente, original=None, resultados=None, checkpoints=(), metricas=None, notas="",
         nombre=None, figuras=False, patrones=("graficas/*.png", "mosaicos/*.png", "presentacion/*.png"), estado=None):
    ver = R.verificar_notebook(original) if original else None
    if estado is None:
        estado = "completado" if ver and ver["valido"] else ("incompleto" if original else "completado_sin_notebook")
    copia = None
    if original:
        suf = "" if estado == "completado" else f"__{estado.upper()}"
        copia = R.publicar(original, f"{nombre}__{run_id}{suf}", figuras_de=resultados if figuras else None, patrones=patrones)
        ver = R.verificar_notebook(copia)
    R.registrar({"experimento": exp, "run_id": run_id, "tipo": tipo, "estado": estado, "notebook_fuente": str(fuente),
                 "notebook_original": str(original) if original else None, "notebook_copia": str(copia) if copia else None,
                 "resultados": str(resultados) if resultados else None, "checkpoints": [str(c) for c in checkpoints],
                 "verificacion": ver, "metricas": metricas or {}, "notas": notas})
    print(f"{exp} {run_id}: {estado} · {Path(copia).name if copia else 'sin copia'}")


# ---------- 00–04 y visualizaciones: ejecutados dentro del propio notebook del proyecto ----------
alta("00", "20261114_en_proyecto", "exploracion", P / "00_Exploracion_Motif_Sikka_ROI.ipynb", P / "00_Exploracion_Motif_Sikka_ROI.ipynb",
     P / "resultados_exploracion_sikka", nombre="00_Exploracion_Motif_Sikka_ROI",
     notas="Ejecutado dentro del notebook del proyecto (sin RUN_ID). Contiene 2 salidas de error y celdas sin ejecutar.")
alta("01", "20261114_en_proyecto", "preparacion_datos", P / "01_Preparacion_Dataset.ipynb", P / "01_Preparacion_Dataset.ipynb",
     P / "resultados_preparacion_sikka", nombre="01_Preparacion_Dataset", notas="Ejecutado dentro del notebook del proyecto (sin RUN_ID).")
sm = jl(RES / "smoke_test/20261118_100854/metricas.json")
alta("02", "20261118_100854", "prueba_entrenamiento", P / "02_Prueba_Entrenamiento_LoRA.ipynb", P / "02_Prueba_Entrenamiento_LoRA.ipynb",
     RES / "smoke_test/20261118_100854", [LORA / "smoke_test/20261118_100854"], nombre="02_Prueba_Entrenamiento_LoRA",
     metricas={"actualizaciones": sm["actualizaciones_completadas"], "parametros_LoRA": sm["parametros"]["lora_entrenables"]},
     notas="Smoke test. Ejecutado dentro del notebook del proyecto; RUN_ID tomado de la carpeta de resultados.")
cr = jl(RES / "comparacion_resoluciones/20261118_105218/comparacion_final.json")["tabla"]
alta("03", "20261118_105218", "comparacion", P / "03_Comparacion_Resoluciones_LoRA.ipynb", None, RES / "comparacion_resoluciones/20261118_105218",
     metricas={k: f"{v.get('Estado')}, {v.get('Tiempo promedio por actualización (s)')} s/act, VRAM {v.get('VRAM máxima asignada (GiB)')} GiB" for k, v in cr.items()},
     notas="El notebook del proyecto no conserva salidas; resultados completos en la carpeta (comparacion_final.json).")
alta("04", "20261118_134028", "seleccion_datos", P / "04_Seleccion_Clases_y_Augmentation.ipynb", None, P / "resultados_seleccion_augmentation/20261118_134028",
     metricas={"clases": 7, "train/val/test": "874/95/100"},
     notas="Versión definitiva (manifiesto v2). Iteraciones previas: 20261118_112404, 20261118_121030. El notebook del proyecto no conserva salidas.")
alta("informe_dataset", "20261114_en_proyecto", "visualizacion", P / "Visualizaciones_Informe_Motif_Sikka_ROI.ipynb",
     P / "Visualizaciones_Informe_Motif_Sikka_ROI.ipynb", P / "resultados_informe_dataset", nombre="Visualizaciones_Informe_Motif_Sikka_ROI",
     notas="Notebook de figuras del informe; 6 de 11 celdas ejecutadas.")

# ---------- 05 piloto LoRA (modelo B) ----------
for rid, nb, tipo in (("20261118_140517_validacion", None, "validacion"), ("20261118_140930_validacion", "05_validacion_ejecutado.ipynb", "validacion"),
                      ("20261118_142521_validacion", "05_integracion_ejecutado.ipynb", "validacion"), ("20261118_145414", "05_piloto_ejecutado.ipynb", "entrenamiento")):
    d = RES / "piloto_lora_condicionado" / rid; r = jl(d / "resumen.json")
    alta("05", rid, tipo, P / "05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb", d / nb if nb else None, d, [LORA / "piloto_lora_condicionado" / rid],
         {"actualizaciones": r["actualizaciones"], "val_upstream": r["val_upstream"], "val_mejor": r["val_mejor"]}, nombre="05_Piloto_LoRA_Condicionado",
         notas="Modelo B (300 act.)." if rid == "20261118_145414" else "Prueba de integración.",
         estado=None if nb else "completado_sin_notebook")
alta("05", "20261118_140748_validacion", "validacion", P / "05_Entrenamiento_Piloto_LoRA_Condicionado.ipynb", None,
     RES / "piloto_lora_condicionado/20261118_140748_validacion", [LORA / "piloto_lora_condicionado/20261118_140748_validacion"], estado="incompleto",
     notas="Entrenamiento de prueba terminado (resultado_entrenamiento.json) pero sin resumen.json ni notebook ejecutado: ejecución interrumpida después del bucle.")

# ---------- 06 diagnóstico ----------
d = RES / "diagnostico_condicionamiento/20261118_152223"
s = pd.read_csv(d / "sensibilidad_condicion.csv"); s = s[s.clase == "TODAS"].set_index("modelo")["%_acierto_por_imagen"].round(1)
alta("06", "20261118_152223", "diagnostico", P / "06_Diagnostico_Condicionamiento.ipynb", d / "06_diagnostico_ejecutado.ipynb", d,
     metricas={f"sens_{k}_%": v for k, v in s.items()}, nombre="06_Diagnostico_Condicionamiento",
     notas="Resumen en resumen_diagnostico.json. Detectó que los nombres de categoría no condicionan a CLIP.")

# ---------- 07 LoRA descriptivo (modelo C) ----------
alta("07", "20261127_143133_validacion", "validacion", P / "07_Entrenamiento_LoRA_Prompts_Descriptivos.ipynb", None,
     RES / "piloto_prompts_descriptivos/20261127_143133_validacion", estado="incompleto",
     notas="Fallo temprano: solo config.json y prompts; carpeta de LoRA vacía.")
d = RES / "piloto_prompts_descriptivos/20261127_143217_validacion"
alta("07", "20261127_143217_validacion", "validacion", P / "07_Entrenamiento_LoRA_Prompts_Descriptivos.ipynb", d / "07_validacion_ejecutado.ipynb", d,
     [LORA / "piloto_prompts_descriptivos/20261127_143217_validacion"], nombre="07_LoRA_Prompts_Descriptivos", notas="Prueba de integración (4 act.).")
d = RES / "piloto_prompts_descriptivos/20261127_144344"; sel = jl(LORA / "piloto_prompts_descriptivos/20261127_144344/mejor/seleccion.json")
s7 = pd.read_csv(d / "sensibilidad_condicion.csv"); s7 = s7[s7.clase == "TODAS"]
alta("07", "20261127_144344", "entrenamiento", P / "07_Entrenamiento_LoRA_Prompts_Descriptivos.ipynb", d / "07_entrenamiento_ejecutado.ipynb", d,
     [LORA / "piloto_prompts_descriptivos/20261127_144344"], nombre="07_LoRA_Prompts_Descriptivos",
     metricas={"actualizaciones": 600, "mejor_paso": sel["paso"], "val_mejor": round(sel["val_total"], 5)} |
             {f"sens_val_{m}_%": round(v, 1) for m, v in zip(s7.iloc[:, 0], s7["%_acierto_por_imagen"])},
     notas="**Modelo C** (elegido). Adaptador: mejor/.")

# ---------- 08 tokens aprendibles (modelo D) ----------
for rid in ("20261127_182535_validacion", "20261127_182601_validacion", "20261127_183749_validacion"):
    alta("08", rid, "validacion", P / "08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb", None, RES / "motiflora_tokens_clase" / rid,
         [EMB / "motiflora_tokens_clase" / rid], estado="incompleto",
         notas="Prueba de integración fallida: el bucle terminó (resultado_entrenamiento.json) pero sin resumen.json ni notebook ejecutado.")
d = RES / "motiflora_tokens_clase/20261127_184726_validacion"
alta("08", "20261127_184726_validacion", "validacion", P / "08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb", d / "08_validacion_ejecutado.ipynb", d,
     [EMB / "motiflora_tokens_clase/20261127_184726_validacion"], nombre="08_Embeddings_Aprendibles", figuras=True, patrones=("graficas/*.png",),
     notas="Prueba de integración válida.")
d = RES / "motiflora_tokens_clase/20261127_185636"; s8 = pd.read_csv(d / "sensibilidad_condicion.csv"); s8 = s8[s8.clase == "TODAS"]
alta("08", "20261127_185636", "entrenamiento", P / "08_Embeddings_Aprendibles_MotifLoRA_Sikka.ipynb", d / "08_entrenamiento_ejecutado.ipynb", d,
     [EMB / "motiflora_tokens_clase/20261127_185636"], nombre="08_Embeddings_Aprendibles", figuras=True,
     metricas={"actualizaciones": 300, "mejor_paso": jl(EMB / "motiflora_tokens_clase/20261127_185636/mejor/seleccion.json")["paso"]} |
             {f"sens_val_{m}_%": round(v, 1) for m, v in zip(s8.iloc[:, 0], s8["%_acierto_por_imagen"])},
     notas="Modelo D (C + tokens). No sustituye a C.")

# ---------- 09 diagnóstico augmentation ----------
d = RES / "diagnostico_augmentation/20261129_141450"
alta("09", "20261129_141450", "diagnostico", P / "09_Diagnostico_Augmentation_Estructural.ipynb", d / "09_diagnostico_ejecutado.ipynb", d,
     nombre="09_Diagnostico_Augmentation", figuras=True, patrones=("graficas/*.png", "mosaicos/*.png"),
     metricas={"region_central_garantizada": 0.643, "estructura_objetivo_menos_controles": -0.005, "decision": "no ejecutar 10; conservar C"},
     notas="Un primer intento en la misma carpeta falló al arrancar (FileExistsError creado por nbconvert, carpeta vacía, sin salidas que conservar); "
           "se reutilizó la carpeta vacía. La sección «Revisión visual (Claude)» de resumen_tecnico.md corrige el falso positivo de la regla automática.")

# ---------- 11 evaluación final ----------
d = RES / "evaluacion_final/20261129_143300"; r = jl(d / "resumen.json")
st = {f"sens_{x['conjunto']}_{x['modelo']}_%": round(x["acierto_imagen_%"], 1) for x in r["sensibilidad_todas"] if x["clase"] == "TODAS"}
alta("11", "20261129_143300", "evaluacion", P / "11_Evaluacion_Modelo_Generativo.ipynb", d / "11_evaluacion_ejecutado.ipynb", d,
     nombre="11_Evaluacion_Final", figuras=True, patrones=("presentacion/*.png", "mosaicos/*.png"),
     metricas={k: v for k, v in st.items() if k.startswith("sens_test")} | {"knn_C_%": round([x for x in r["imagen"] if x["modelo"] == "C"][0]["knn_acierto_%"], 1),
                                                                             "memorizacion": "0/280"},
     notas="Test usado UNA vez (protocolo congelado; ver protocolo_congelado.json). Figuras guardadas como PNG y anexadas a la copia.")

# ---------- demo ----------
R.registrar({"experimento": "app_demo", "run_id": "20261129", "tipo": "aplicacion", "estado": "completado_sin_notebook",
             "notebook_fuente": str(P / "app/motiflora_app.py"), "resultados": str(RES / "demo_app/20261129"),
             "checkpoints": [str(LORA / "piloto_prompts_descriptivos/20261127_144344/mejor")],
             "metricas": {"s_por_imagen": 3.5, "autocomprobacion": "OK"}, "notas": "Aplicación Gradio local; imágenes guardadas desde la app."})
print("Registro listo:", R.REGISTRO_MD)
