"""Ejecuta un notebook fuente guardando SIEMPRE una versión ejecutada y registrando el resultado.

    .venv/bin/python herramientas/ejecutar_notebook.py <notebook_fuente.ipynb> \
        --experimento 12 --nombre 12_Auditoria_Datos --tipo diagnostico \
        --res-base /home/ronaldo/modelos/generativos/resultados/auditoria_datos \
        [--var-run-id MOTIF12_RUN_ID] [--env CLAVE=VALOR ...] [--checkpoints RUTA ...]

Garantías:
- El RUN_ID se genera aquí y se pasa al notebook por variable de entorno; resultados en <res-base>/<RUN_ID>/.
- Tras CADA celda se guarda el progreso en notebooks_ejecutados/en_curso/ (sobrevive a un apagado).
- Éxito: <res-base>/<RUN_ID>/<fuente>_ejecutado.ipynb + copia notebooks_ejecutados/<nombre>__<RUN_ID>.ipynb,
  verificada (todas las celdas ejecutadas, con salidas, sin errores) y registrada como «completado».
- Fallo: se guarda el notebook parcial con el error como ..._FALLIDO.ipynb y se registra como «fallido».
- Registro en tiempo real: notebooks_ejecutados/logs/<nombre>__<RUN_ID>.log (nunca en /tmp).
- El notebook fuente no se modifica.
"""
import argparse
import json
import os
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

sys.path.insert(0, str(Path(__file__).parent))
import registro  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("fuente")
ap.add_argument("--experimento", required=True)
ap.add_argument("--nombre", required=True)
ap.add_argument("--tipo", required=True)
ap.add_argument("--res-base", required=True)
ap.add_argument("--var-run-id", default="MOTIF_RUN_ID")
ap.add_argument("--run-id", default=None)
ap.add_argument("--env", action="append", default=[])
ap.add_argument("--checkpoints", action="append", default=[])
ap.add_argument("--notas", default="")
a = ap.parse_args()

fuente = Path(a.fuente).resolve()
run_id = a.run_id or datetime.now().strftime("%Y%m%d_%H%M%S")
res_dir = Path(a.res_base) / run_id
if res_dir.exists() and any(res_dir.iterdir()):
    sys.exit(f"{res_dir} ya existe y no está vacía: no se sobrescribe")
for d in ("logs", "en_curso", "fallidos"):
    (registro.NB_DIR / d).mkdir(parents=True, exist_ok=True)
log_path = registro.NB_DIR / "logs" / f"{a.nombre}__{run_id}.log"
en_curso = registro.NB_DIR / "en_curso" / f"{a.nombre}__{run_id}__EN_CURSO.ipynb"
log = open(log_path, "a", buffering=1)
def L(msg):
    log.write(f"[{datetime.now().isoformat(timespec='seconds')}] {msg}\n"); print(msg, flush=True)

os.environ[a.var_run_id] = run_id
for kv in a.env:
    k, v = kv.split("=", 1); os.environ[k] = v
base = {"experimento": a.experimento, "run_id": run_id, "tipo": a.tipo, "notebook_fuente": str(fuente),
        "resultados": str(res_dir), "checkpoints": a.checkpoints, "notas": a.notas,
        "inicio": datetime.now().isoformat(timespec="seconds"), "log": str(log_path), "pid": os.getpid()}
registro.registrar({**base, "estado": "en_curso", "notebook_copia": str(en_curso)})
L(f"Inicio {a.nombre} · RUN_ID {run_id} · resultados {res_dir} · {a.var_run_id}={run_id} · env {a.env}")

nb = nbformat.read(fuente, as_version=4)
nb.metadata["motiflora_ejecucion"] = {"run_id": run_id, "fuente": str(fuente), "inicio": base["inicio"], "env": a.env}
t_celda = {"t": time.time()}

def al_ejecutar_celda(cell, cell_index, **_):
    dt = time.time() - t_celda["t"]; t_celda["t"] = time.time()
    err = any(o.get("output_type") == "error" for o in cell.get("outputs", []))
    L(f"celda {cell_index} {'ERROR' if err else 'ok'} ({dt:.0f} s)")
    nbformat.write(nb, en_curso)            # progreso persistente tras cada celda

cliente = NotebookClient(nb, timeout=None, kernel_name="python3", resources={"metadata": {"path": str(fuente.parent)}},
                         on_cell_executed=al_ejecutar_celda)
estado, error = "completado", None
try:
    cliente.execute()
except CellExecutionError as e:
    import re
    estado, error = "fallido", re.sub(r"\x1b\[[0-9;]*m", "", str(e)).strip().splitlines()[-1][:500]
except BaseException as e:                  # Ctrl-C, kernel muerto, etc.
    estado, error = "fallido", f"{type(e).__name__}: {e}"[:500]
    L(traceback.format_exc())
nb.metadata["motiflora_ejecucion"].update({"fin": datetime.now().isoformat(timespec="seconds"), "estado": estado, "error": error})

if estado == "completado":
    original = res_dir / f"{fuente.stem}_ejecutado.ipynb"
    res_dir.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, original)
    ver = registro.verificar_notebook(original)
    if not ver["valido"]:
        estado, error = "incompleto", f"verificación de salidas no superada: {ver}"
else:
    destino_dir = res_dir if res_dir.exists() else registro.NB_DIR / "fallidos"
    original = destino_dir / f"{fuente.stem}__{run_id}__FALLIDO.ipynb"
    nbformat.write(nb, original)
    ver = registro.verificar_notebook(original)

sufijo = "" if estado == "completado" else f"__{estado.upper()}"
copia = registro.publicar(original, f"{a.nombre}__{run_id}{sufijo}")
metricas = {}
rj = res_dir / "resumen.json"
if rj.exists():
    r = json.loads(rj.read_text()); metricas = r.get("metricas_principales", {})
    if estado == "completado" and r.get("estado") not in (None, "completado"):
        estado, error = "incompleto", f"resumen.json declara estado={r.get('estado')}"
registro.registrar({**base, "estado": estado, "notebook_original": str(original), "notebook_copia": str(copia),
                    "verificacion": ver, "metricas": metricas, "fin": datetime.now().isoformat(timespec="seconds"),
                    "notas": (a.notas + (f" · ERROR: {error}" if error else "")).strip(" ·")})
if en_curso.exists():
    en_curso.unlink()                       # sustituido por la versión final (ejecutada o FALLIDO), ya guardada
L(f"FIN · estado {estado} · {ver} · notebook {original} · copia {copia}" + (f" · error {error}" if error else ""))
sys.exit(0 if estado == "completado" else 1)
