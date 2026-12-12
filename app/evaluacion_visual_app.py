"""MotifLoRA-Sikka — Evaluación visual del modelo C (aplicación local, sin GPU).

Muestra las 70 imágenes generadas por C (notebook 11) junto a referencias reales y registra la evaluación humana
según la rúbrica de herramientas/evaluacion_visual.py. Las respuestas se guardan tras cada imagen en
<RUN 11b>/evaluacion_visual/respuestas_<evaluador>.csv (una por evaluador; nunca se borran ni se rellenan solas).

    cd /home/ronaldo/proyectos/ModelosGenerativos
    .venv/bin/python app/evaluacion_visual_app.py            # http://127.0.0.1:7861
    .venv/bin/python app/evaluacion_visual_app.py --run 20261129_160055
"""
import os

os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"
import argparse
import shutil
import sys
from datetime import datetime
from pathlib import Path

import gradio as gr
import pandas as pd

PROYECTO = Path("/home/ronaldo/proyectos/ModelosGenerativos")
sys.path.insert(0, str(PROYECTO / "herramientas"))
import evaluacion_visual as EV  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--run", default=None, help="RUN_ID del notebook 11b (por defecto, el más reciente completado)")
ap.add_argument("--puerto", type=int, default=7861)
ap.add_argument("--base", default="/home/ronaldo/modelos/generativos/resultados/validacion_visual", help="solo para pruebas")
a = ap.parse_args()
BASE = Path(a.base)
RUN = BASE / (a.run or sorted(p.name for p in BASE.iterdir() if (p / "resumen.json").exists())[-1])
DIR_EV = RUN / "evaluacion_visual"
PLANTILLA = DIR_EV / "plantilla_evaluacion_visual.csv"
REFS = pd.read_csv(RUN / "tablas" / "referencias_reales.csv")
assert PLANTILLA.exists(), PLANTILLA


def ruta_respuestas(evaluador):
    nombre = "".join(ch for ch in evaluador.strip().lower().replace(" ", "_") if ch.isalnum() or ch == "_")
    if not nombre:
        raise gr.Error("Escribe tu nombre de evaluador antes de empezar.")
    p = DIR_EV / f"respuestas_{nombre}.csv"
    if not p.exists():
        shutil.copy2(PLANTILLA, p)       # copia de la plantilla vacía; la plantilla original no se toca
    return p


def cargar(evaluador):
    return EV.leer(ruta_respuestas(evaluador)).sort_values("orden_revision", key=lambda s: s.astype(int)).reset_index(drop=True)


def completa(f):
    return f["motivo_presente"] != "" and all(f[c] != "" for c in EV.ESCALAS)


def vista(evaluador, i):
    df = cargar(evaluador); i = max(0, min(int(i), len(df) - 1)); f = df.iloc[i]
    hechas = sum(completa(r) for _, r in df.iterrows())
    refs = [(r, f"REFERENCIA REAL {k + 1} (train) — no generada") for k, r in enumerate(REFS[REFS.categoria == f["categoria"]].archivo)]
    info = (f"### Imagen {i + 1} de {len(df)} · `{f['id']}`\n**Categoría pedida:** {f['categoria']} · **semilla** {f['semilla']}\n\n"
            f"**Rasgo esperado:** {EV.RASGO[f['categoria']]}\n\n**Prompt:** `{f['prompt']}`\n\n"
            f"Progreso: **{hechas}/{len(df)}** imágenes evaluadas por *{evaluador}*" + (" · ✅ esta ya está evaluada" if completa(f) else ""))
    return (i, f["archivo"], refs, info, f["motivo_presente"] or None, f["fidelidad_estructural"] or None,
            f["apariencia_textil"] or None, f["calidad_visual"] or None, f["observaciones"])


def guardar(evaluador, i, motivo, fid, tex, cal, obs, paso):
    p = ruta_respuestas(evaluador); df = cargar(evaluador); i = int(i)
    if motivo or fid or tex or cal or obs:
        if not (motivo and fid and tex and cal):
            raise gr.Error("Completa las cuatro valoraciones (o deja todas vacías) antes de guardar.")
        df.loc[i, ["motivo_presente", "fidelidad_estructural", "apariencia_textil", "calidad_visual", "observaciones", "evaluador", "fecha"]] = \
            [motivo, fid, tex, cal, (obs or "").replace(";", ",").replace("\n", " "), evaluador, datetime.now().isoformat(timespec="seconds")]
        tmp = p.with_suffix(".tmp"); df.to_csv(tmp, sep=EV.SEP, index=False, encoding=EV.CODIF); tmp.replace(p)
    return vista(evaluador, i + paso)


def siguiente_pendiente(evaluador):
    df = cargar(evaluador)
    pend = [k for k, r in df.iterrows() if not completa(r)]
    return vista(evaluador, pend[0] if pend else len(df) - 1)


def resumen(evaluador):
    p = ruta_respuestas(evaluador); res, prob = EV.resumir(EV.leer(p))
    salida = DIR_EV / f"resumen_{p.stem.replace('respuestas_', '')}_{datetime.now():%Y%m%d_%H%M%S}.csv"
    res.round(2).to_csv(salida, sep=EV.SEP, encoding=EV.CODIF)
    nota = f"Guardado en `{salida}`. n = imágenes con las 4 valoraciones completas; IC95 de Wilson para la tasa de motivo presente."
    return res.round(2).reset_index(), (prob if len(prob) else pd.DataFrame({"problemas": ["ninguno"]})), nota


def galeria(cat, ):
    inv = pd.read_csv(RUN / "tablas" / "inventario_imagenes_C.csv"); g = inv[inv.categoria == cat].sort_values("semilla")
    gen = [(r.archivo, f"GENERADA C · semilla {r.semilla}") for r in g.itertuples()]
    refs = [(r, f"REFERENCIA REAL {k + 1} (train)") for k, r in enumerate(REFS[REFS.categoria == cat].archivo)]
    return f"**{cat}** — rasgo esperado: {EV.RASGO[cat]}\n\n**Prompt:** `{g.prompt.iloc[0]}`", gen, refs


opc = lambda campo: [(f"{k} — {v}", str(k)) for k, v in EV.RUBRICA[campo].items()]
with gr.Blocks(title="MotifLoRA-Sikka — Evaluación visual") as demo:
    gr.Markdown(f"# MotifLoRA-Sikka — Evaluación visual del modelo C\nRUN `{RUN.name}` · 70 imágenes generadas (10 por categoría, sin selección). "
                "Las **referencias reales** son fotos de entrenamiento y **no se evalúan**. Las respuestas se guardan al pulsar «Guardar».")
    with gr.Tab("Evaluar"):
        with gr.Row():
            evaluador = gr.Textbox(label="Evaluador (tu nombre)", scale=3)
            b_ini = gr.Button("Empezar / ir a la siguiente pendiente", variant="primary", scale=2)
        idx = gr.State(0)
        with gr.Row():
            with gr.Column(scale=3):
                img = gr.Image(label="Imagen GENERADA a evaluar", type="filepath", height=560, interactive=False)
            with gr.Column(scale=2):
                info = gr.Markdown()
                refs = gr.Gallery(label="Referencias reales de esta categoría (no generadas)", columns=2, height=320, object_fit="contain")
        motivo = gr.Radio([("sí — " + EV.RUBRICA["motivo_presente"]["si"], "si"), ("no — " + EV.RUBRICA["motivo_presente"]["no"], "no")],
                          label="1. ¿Está presente el motivo solicitado?")
        fid = gr.Radio(opc("fidelidad_estructural"), label="2. Fidelidad estructural (1–5)")
        tex = gr.Radio(opc("apariencia_textil"), label="3. Apariencia textil (1–5)")
        cal = gr.Radio(opc("calidad_visual"), label="4. Calidad visual (1–5)")
        obs = gr.Textbox(label="5. Observaciones", lines=2)
        with gr.Row():
            b_ant = gr.Button("← Guardar y anterior"); b_sig = gr.Button("Guardar y siguiente →", variant="primary")
        salidas = [idx, img, refs, info, motivo, fid, tex, cal, obs]
        b_ini.click(siguiente_pendiente, evaluador, salidas)
        b_sig.click(lambda *x: guardar(*x, 1), [evaluador, idx, motivo, fid, tex, cal, obs], salidas)
        b_ant.click(lambda *x: guardar(*x, -1), [evaluador, idx, motivo, fid, tex, cal, obs], salidas)
    with gr.Tab("Galería"):
        cat = gr.Dropdown(list(EV.RASGO), value="burung", label="Categoría")
        g_info = gr.Markdown()
        g_ref = gr.Gallery(label="REFERENCIAS REALES (train) — no generadas", columns=4, height=260, object_fit="contain")
        g_gen = gr.Gallery(label="GENERADAS por C (10 de 10, sin selección) — clic para ampliar", columns=5, height=560, object_fit="contain")
        cat.change(galeria, cat, [g_info, g_gen, g_ref]); demo.load(galeria, cat, [g_info, g_gen, g_ref])
    with gr.Tab("Resumen"):
        ev2 = gr.Textbox(label="Evaluador"); b_res = gr.Button("Calcular resumen", variant="primary")
        t_res = gr.Dataframe(label="Resumen por categoría"); t_prob = gr.Dataframe(label="Filas con problemas (excluidas)"); n_res = gr.Markdown()
        b_res.click(resumen, ev2, [t_res, t_prob, n_res])
    with gr.Tab("Rúbrica"):
        gr.Markdown(EV.rubrica_markdown())

demo.queue(default_concurrency_limit=1)
demo.launch(server_name="127.0.0.1", server_port=a.puerto, share=False, inbrowser=False, show_error=True,
            allowed_paths=sorted({str(RUN)} | {str(Path(p).parent) for p in REFS.archivo}
                                 | {str(Path(p).parent) for p in pd.read_csv(RUN / "tablas" / "inventario_imagenes_C.csv").archivo}))
