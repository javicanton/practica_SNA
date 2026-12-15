"""Crea la versión de la pieza para el repositorio de El Faro de Puerto Vera (ui1_farodigital).

Uso: python scripts/exportar_faro.py RUTA_AL_REPO_ui1_farodigital
Toma index.html (generado por exportar_json.py) y convierte los enlaces absolutos al sitio del medio
en enlaces relativos, para que la pieza funcione dentro del propio medio.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOMBRE = "2026-10-red-bulo-agua-contaminada.html"
FARO = "https://javicanton.github.io/ui1_farodigital/"

destino = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "faro"
destino.mkdir(exist_ok=True)
html = (ROOT / "index.html").read_text(encoding="utf-8").replace(FARO, "")
(destino / NOMBRE).write_text(html, encoding="utf-8")
print("Pieza escrita en", destino / NOMBRE)
