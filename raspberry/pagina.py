"""Sottoapp Raspberry: temperatura, memoria e disco."""
import shutil
from pathlib import Path

from flask import Blueprint, render_template_string

TITOLO = "Raspberry"
bp = Blueprint("raspberry", __name__)

PAGINA = """<!doctype html>
<html lang="it">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Raspberry</title>
<link rel="stylesheet" href="/static/stile.css">
<p><a href="/">← Home</a></p>
<h1>Raspberry</h1>
{% for nome, valore in valori %}
<div class="blocco"><strong>{{ nome }}</strong><span>{{ valore }}</span></div>
{% endfor %}
</html>"""


def temperatura():
    try:
        gradi = int(Path("/sys/class/thermal/thermal_zone0/temp").read_text()) / 1000
    except (OSError, ValueError):
        return "non disponibile"
    return f"{gradi:.0f} °C"


def memoria():
    righe = Path("/proc/meminfo").read_text().splitlines()
    kb = {r.split(":")[0]: int(r.split()[1]) for r in righe}
    return f"{kb['MemAvailable'] // 1024} MB liberi su {kb['MemTotal'] // 1024}"


def disco():
    uso = shutil.disk_usage("/")
    return f"{uso.free / 1e9:.1f} GB liberi su {uso.total / 1e9:.1f}"


def riassunto():
    return f"Temperatura: {temperatura()}"


@bp.get("/")
def pagina():
    return render_template_string(PAGINA, valori=[
        ("Temperatura", temperatura()), ("Memoria", memoria()), ("Disco", disco())])
