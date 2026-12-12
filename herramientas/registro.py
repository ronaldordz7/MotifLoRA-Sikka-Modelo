"""Registro de experimentos de MotifLoRA-Sikka.

- verificar_notebook(): comprueba que un notebook ejecutado contiene realmente salidas (no solo código).
- publicar(): copia un notebook ejecutado a notebooks_ejecutados/ con nombre claro y RUN_ID, sin sobrescribir;
  opcionalmente le añade al final las figuras PNG guardadas por la ejecución (si no estaban incrustadas).
- registrar(): inserta/actualiza la entrada de una ejecución en notebooks_ejecutados/registro_experimentos.json
  y regenera REGISTRO_EXPERIMENTOS.md en la raíz del proyecto.

Ningún archivo de resultados, notebook fuente ni checkpoint se modifica.
"""
import base64
import copy
import hashlib
import io
import json
from datetime import datetime
from pathlib import Path

PROYECTO = Path("/home/ronaldo/proyectos/ModelosGenerativos")
NB_DIR = PROYECTO / "notebooks_ejecutados"
REGISTRO_JSON = NB_DIR / "registro_experimentos.json"
REGISTRO_MD = PROYECTO / "REGISTRO_EXPERIMENTOS.md"
MODELOS = Path("/home/ronaldo/modelos/generativos")
ESTADOS = {"completado", "completado_sin_notebook", "incompleto", "fallido", "en_curso"}


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def verificar_notebook(ruta):
    """Cuenta celdas de código, ejecutadas, con salida, errores e imágenes (incrustadas + anexadas)."""
    nb = json.loads(Path(ruta).read_text())
    cod = [c for c in nb["cells"] if c["cell_type"] == "code"]
    salidas = [o for c in cod for o in c.get("outputs", [])]
    r = {"celdas_codigo": len(cod),
         "ejecutadas": sum(1 for c in cod if c.get("execution_count")),
         "con_salida": sum(1 for c in cod if c.get("outputs")),
         "errores": sum(1 for o in salidas if o.get("output_type") == "error"),
         "imagenes_incrustadas": sum(1 for o in salidas if "image/png" in o.get("data", {}) or "image/jpeg" in o.get("data", {})),
         "figuras_anexadas": sum(len(c.get("attachments", {})) for c in nb["cells"] if c["cell_type"] == "markdown"),
         "tablas_html": sum(1 for o in salidas if "text/html" in o.get("data", {}))}
    r["valido"] = r["celdas_codigo"] > 0 and r["ejecutadas"] == r["celdas_codigo"] and r["con_salida"] > 0 and r["errores"] == 0
    return r


def _celdas_figuras(carpeta, patrones, max_ancho=1600):
    from PIL import Image
    carpeta = Path(carpeta)
    rutas = []
    for p in patrones:
        for f in sorted(carpeta.glob(p)):
            if f not in rutas:
                rutas.append(f)
    celdas = [{"cell_type": "markdown", "metadata": {}, "source":
               "---\n# Figuras guardadas por esta ejecución (anexadas después, sin reejecutar)\n\n"
               f"Estas figuras se generaron durante la ejecución y se guardaron como PNG en `{carpeta}`. "
               "Se incrustan aquí (redimensionadas, JPEG) para poder consultarlas desde el notebook. "
               "Los originales a resolución completa siguen en esa carpeta."}]
    for f in rutas:
        im = Image.open(f).convert("RGB")
        if im.width > max_ancho:
            im = im.resize((max_ancho, round(im.height * max_ancho / im.width)), Image.Resampling.LANCZOS)
        b = io.BytesIO(); im.save(b, "JPEG", quality=85)
        nombre = f.name.replace(" ", "_").rsplit(".", 1)[0] + ".jpg"
        rel = f.relative_to(carpeta)
        celdas.append({"cell_type": "markdown", "metadata": {}, "source": f"**{rel}**\n\n![{rel}](attachment:{nombre})",
                       "attachments": {nombre: {"image/jpeg": base64.b64encode(b.getvalue()).decode()}}})
    return celdas, [str(r) for r in rutas]


def publicar(origen, nombre, figuras_de=None, patrones=("graficas/*.png", "mosaicos/*.png", "presentacion/*.png")):
    """Copia `origen` a notebooks_ejecutados/<nombre>.ipynb. No sobrescribe nunca un archivo distinto."""
    NB_DIR.mkdir(exist_ok=True)
    destino = NB_DIR / f"{nombre}.ipynb"
    nb = json.loads(Path(origen).read_text())
    anexadas = []
    if figuras_de:
        nb = copy.deepcopy(nb)
        celdas, anexadas = _celdas_figuras(figuras_de, patrones)
        nb["cells"] += celdas
    nb.setdefault("metadata", {})["motiflora_copia"] = {"origen": str(origen), "sha256_origen": sha256(origen),
                                                        "copiado": datetime.now().isoformat(timespec="seconds"),
                                                        "figuras_anexadas": len(anexadas)}
    texto = json.dumps(nb, ensure_ascii=False, indent=1)
    if destino.exists():
        previo = json.loads(destino.read_text()).get("metadata", {}).get("motiflora_copia", {})
        if previo.get("sha256_origen") == sha256(origen):
            return destino            # ya publicado desde el mismo origen
        raise FileExistsError(f"{destino} ya existe con otro contenido; no se sobrescribe")
    destino.write_text(texto)
    return destino


def cargar():
    return json.loads(REGISTRO_JSON.read_text()) if REGISTRO_JSON.exists() else {"entradas": []}


def registrar(entrada):
    """Inserta o actualiza (por notebook+run_id) una entrada; guarda historial de cambios de estado."""
    assert entrada["estado"] in ESTADOS, entrada["estado"]
    reg = cargar()
    clave = (entrada["experimento"], entrada["run_id"])
    entrada["actualizado"] = datetime.now().isoformat(timespec="seconds")
    for i, e in enumerate(reg["entradas"]):
        if (e["experimento"], e["run_id"]) == clave:
            hist = e.get("historial", []) + [{"estado": e["estado"], "fecha": e.get("actualizado")}]
            reg["entradas"][i] = {**e, **entrada, "historial": hist}
            break
    else:
        reg["entradas"].append(entrada)
    reg["entradas"].sort(key=lambda e: (e["experimento"], e["run_id"]))
    NB_DIR.mkdir(exist_ok=True)
    tmp = REGISTRO_JSON.with_suffix(".tmp"); tmp.write_text(json.dumps(reg, indent=2, ensure_ascii=False)); tmp.replace(REGISTRO_JSON)
    regenerar_md()
    return entrada


def revisar_interrumpidas():
    """Marca como «incompleto» toda ejecución «en_curso» cuyo proceso ya no existe (p. ej., tras un apagado).
    Conserva el notebook parcial EN_CURSO (guardado tras cada celda) como evidencia."""
    import os
    cambios = []
    for e in cargar()["entradas"]:
        if e["estado"] == "en_curso" and not (e.get("pid") and os.path.exists(f"/proc/{e['pid']}")):
            parcial = Path(e.get("notebook_copia", ""))
            ver = verificar_notebook(parcial) if parcial.is_file() else None
            registrar({**e, "estado": "incompleto", "verificacion": ver,
                       "notas": (e.get("notas", "") + " · INTERRUMPIDA (proceso inexistente); notebook parcial conservado").strip(" ·")})
            cambios.append(e["run_id"])
    return cambios


def _corta(p):
    return str(p).replace(str(MODELOS), "~modelos").replace(str(PROYECTO) + "/", "") if p else "—"


def regenerar_md():
    reg = cargar()
    ic = {"completado": "✅ completado", "completado_sin_notebook": "☑️ completado (sin notebook ejecutado)",
          "incompleto": "⚠️ incompleto", "fallido": "❌ fallido", "en_curso": "⏳ en curso"}
    L = ["# Registro de experimentos · MotifLoRA-Sikka", "",
         f"_Generado automáticamente por `herramientas/registro.py` · {datetime.now().isoformat(timespec='seconds')}._ "
         "Fuente de verdad: `notebooks_ejecutados/registro_experimentos.json`.", "",
         "`~modelos` = `/home/ronaldo/modelos/generativos`. Los notebooks ejecutados (con salidas) están en "
         "`notebooks_ejecutados/`; los notebooks de la raíz del proyecto son las **versiones fuente** (sin salidas).", "",
         "## Resumen", "", "| exp. | RUN_ID | tipo | estado | notebook ejecutado | métricas principales |", "|---|---|---|---|---|---|"]
    for e in reg["entradas"]:
        met = "; ".join(f"{k}: {v}" for k, v in (e.get("metricas") or {}).items()) or "—"
        nbe = f"[{Path(e['notebook_copia']).name}]({_corta(e['notebook_copia'])})" if e.get("notebook_copia") else "—"
        L.append(f"| {e['experimento']} | `{e['run_id']}` | {e.get('tipo', '')} | {ic[e['estado']]} | {nbe} | {met} |")
    L += ["", "## Detalle", ""]
    for e in reg["entradas"]:
        v = e.get("verificacion") or {}
        L += [f"### {e['experimento']} · `{e['run_id']}` — {ic[e['estado']]}", "",
              f"- **Notebook fuente:** `{_corta(e.get('notebook_fuente'))}`",
              f"- **Notebook ejecutado (original):** `{_corta(e.get('notebook_original'))}`",
              f"- **Copia en el proyecto:** `{_corta(e.get('notebook_copia'))}`",
              f"- **Resultados:** `{_corta(e.get('resultados'))}`",
              f"- **Checkpoints / adaptadores:** " + (", ".join(f"`{_corta(c)}`" for c in e.get("checkpoints", [])) or "—"),
              f"- **Verificación de salidas:** " + (f"{v.get('ejecutadas')}/{v.get('celdas_codigo')} celdas ejecutadas, "
                                                   f"{v.get('con_salida')} con salida, {v.get('errores')} errores, "
                                                   f"{v.get('imagenes_incrustadas')} imágenes incrustadas, "
                                                   f"{v.get('figuras_anexadas', 0)} figuras anexadas" if v else "—")]
        if e.get("metricas"):
            L.append("- **Métricas principales:** " + "; ".join(f"{k}: {x}" for k, x in e["metricas"].items()))
        if e.get("notas"):
            L.append(f"- **Notas:** {e['notas']}")
        L.append("")
    REGISTRO_MD.write_text("\n".join(L))


if __name__ == "__main__":
    import sys
    if "--revisar" in sys.argv:
        print("Marcadas como incompletas:", revisar_interrumpidas())
    regenerar_md(); print("REGISTRO_EXPERIMENTOS.md regenerado")
