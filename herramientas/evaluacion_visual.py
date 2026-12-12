"""Evaluación visual humana del modelo C: rúbrica, plantilla y análisis.

Este módulo NO genera calificaciones: solo define la rúbrica, crea la plantilla vacía y resume lo que el evaluador
haya registrado (indicando siempre el tamaño de muestra n). Lo usan el notebook 11b y app/evaluacion_visual_app.py.
"""
import math
from pathlib import Path

import numpy as np
import pandas as pd

SEP = ";"                     # separador compatible con Excel en configuración regional española
CODIF = "utf-8-sig"
CAMPOS = ["motivo_presente", "fidelidad_estructural", "apariencia_textil", "calidad_visual", "observaciones"]
ESCALAS = ["fidelidad_estructural", "apariencia_textil", "calidad_visual"]

RASGO = {
    "burung": "aves estilizadas de cola larga entre ramas y flores",
    "manu_ata_bian": "filas de figuras humanas altas con los brazos levantados",
    "medeng_laa_waler": "columnas verticales de grandes medallones ovalados rellenos de ornamentos",
    "medeng_talin": "celosía densa de rombos de líneas finas con pequeñas flores cruciformes",
    "medeng_turan_rua": "un gran medallón romboidal central, simétrico, con ornamentos de ganchos",
    "ruha": "ciervos con astas ramificadas entre flores y ramas",
    "sese_weor": "grandes figuras angulares con estrellas radiales, ganchos y espirales en S",
}

RUBRICA = {
    "motivo_presente": {
        "si": "Se reconoce al menos una instancia clara del elemento característico de la categoría (ver «rasgo»).",
        "no": "No aparece, o solo hay formas genéricas (p. ej. una celosía cualquiera) que podrían ser de otra categoría.",
    },
    "fidelidad_estructural": {
        1: "Estructura de otra categoría o sin relación con la pedida.",
        2: "Solo elementos vagos o genéricos (p. ej. celosía o zigzag sin el rasgo característico).",
        3: "El rasgo es reconocible, pero con errores importantes de forma, proporción o disposición.",
        4: "Estructura correcta con desviaciones menores respecto a las referencias reales.",
        5: "Forma y disposición comparables a las referencias reales de la categoría.",
    },
    "apariencia_textil": {
        1: "No parece un tejido (ilustración, pintura u otro objeto).",
        2: "Textura de tejido artificial o inconsistente en la imagen.",
        3: "Parece un tejido, pero no un ikat de Sikka (paleta o trama ajenas).",
        4: "Ikat creíble, con algún artefacto (bordes, colores fuera de la paleta habitual).",
        5: "Trama, paleta y textura indistinguibles de las fotografías reales.",
    },
    "calidad_visual": {
        1: "Artefactos graves: ruido, manchas o regiones corruptas que dominan la imagen.",
        2: "Artefactos evidentes que distraen a simple vista.",
        3: "Aceptable, con artefactos visibles.",
        4: "Buena; solo artefactos menores al ampliar.",
        5: "Sin artefactos apreciables.",
    },
}


def rubrica_markdown():
    L = ["# Rúbrica de evaluación visual · modelo C", "",
         "Evalúa cada imagen **generada** con la categoría pedida a la vista. Las imágenes marcadas como "
         "«REFERENCIA REAL» son fotografías de entrenamiento y **no se evalúan**.", "",
         "## Rasgo característico por categoría", ""]
    L += [f"- **{c}**: {r}" for c, r in RASGO.items()]
    L += ["", "## 1. Presencia del motivo solicitado (sí / no)", ""]
    L += [f"- **{k}**: {v}" for k, v in RUBRICA["motivo_presente"].items()]
    for campo, tit in (("fidelidad_estructural", "2. Fidelidad estructural (1–5)"), ("apariencia_textil", "3. Apariencia textil (1–5)"),
                       ("calidad_visual", "4. Calidad visual (1–5)")):
        L += ["", f"## {tit}", ""] + [f"- **{k}**: {v}" for k, v in RUBRICA[campo].items()]
    L += ["", "## 5. Observaciones", "", "Texto libre: qué falta, qué sobra, artefactos o parecido con alguna referencia concreta.", "",
          "## Recomendaciones", "",
          "- Evalúa en el orden propuesto (aleatorio con semilla fija) para no comparar siempre las mismas categorías seguidas.",
          "- No consultes las métricas automáticas antes de terminar, para que no condicionen tu juicio.",
          "- Una fila sin todas las respuestas se considera **no evaluada** y no entra en los promedios."]
    return "\n".join(L)


def crear_plantilla(inventario, ruta, semilla_orden=42):
    """inventario: DataFrame con id, categoria, semilla, archivo, prompt. Orden de revisión aleatorio y reproducible."""
    df = inventario[["id", "categoria", "semilla", "archivo", "prompt"]].copy()
    rng = np.random.default_rng(semilla_orden)
    df.insert(0, "orden_revision", rng.permutation(len(df)) + 1)
    df = df.sort_values("orden_revision").reset_index(drop=True)
    for c in CAMPOS + ["evaluador", "fecha"]:
        df[c] = ""
    df.to_csv(ruta, sep=SEP, index=False, encoding=CODIF)
    return df


def leer(ruta):
    return pd.read_csv(ruta, sep=SEP, encoding=CODIF, dtype=str, keep_default_na=False)


def validar(df):
    """Devuelve (df_valido, problemas). Filas incompletas o con valores fuera de rango se excluyen y se informan."""
    problemas, ok = [], []
    for _, f in df.iterrows():
        m = str(f["motivo_presente"]).strip().lower().replace("í", "i")
        vals = [str(f[c]).strip() for c in ESCALAS]
        if m == "" and all(v == "" for v in vals):
            continue                                      # sin evaluar
        err = []
        if m not in ("si", "no"):
            err.append("motivo_presente debe ser si/no")
        for c, v in zip(ESCALAS, vals):
            if v not in {"1", "2", "3", "4", "5"}:
                err.append(f"{c} debe ser 1–5")
        if err:
            problemas.append({"id": f["id"], "problemas": "; ".join(err)})
        else:
            ok.append({**f.to_dict(), "motivo_presente": 1 if m == "si" else 0, **{c: int(v) for c, v in zip(ESCALAS, vals)}})
    return pd.DataFrame(ok), pd.DataFrame(problemas)


def wilson(k, n, z=1.96):
    if n == 0:
        return (math.nan, math.nan)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - r) / d, (c + r) / d)


def resumir(df_total):
    """Resumen por categoría y global. Solo filas completas; n = imágenes evaluadas."""
    v, prob = validar(df_total)
    total = df_total.groupby("categoria").size().rename("imagenes")
    if v.empty:
        res = pd.DataFrame({"imagenes": total, "evaluadas_n": 0})
        return res, prob
    filas = []
    for cat, g in list(v.groupby("categoria")) + [("TODAS", v)]:
        n = len(g); k = int(g["motivo_presente"].sum()); lo, hi = wilson(k, n)
        fila = {"categoria": cat, "imagenes": int(total.sum() if cat == "TODAS" else total.get(cat, 0)), "evaluadas_n": n,
                "motivo_presente_%": 100 * k / n, "motivo_IC95_lo_%": 100 * lo, "motivo_IC95_hi_%": 100 * hi}
        for c in ESCALAS:
            fila[f"{c}_media"] = g[c].mean(); fila[f"{c}_desv"] = g[c].std(ddof=1) if n > 1 else math.nan
            fila[f"{c}_%>=4"] = 100 * (g[c] >= 4).mean()
        filas.append(fila)
    res = pd.DataFrame(filas).set_index("categoria")
    faltan = [c for c in total.index if c not in res.index]
    for c in faltan:
        res.loc[c, ["imagenes", "evaluadas_n"]] = [int(total[c]), 0]
    return res, prob
