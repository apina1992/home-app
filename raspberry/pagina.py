"""Sottoapp Raspberry: stato generale, temperatura, processore, memoria e disco."""
import shutil
import time
from pathlib import Path

from flask import Blueprint, render_template_string

TITOLO = "Raspberry"
bp = Blueprint("raspberry", __name__)

# Oltre questi valori lo stato diventa "Da controllare".
SOGLIA_TEMPERATURA = 75  # gradi
SOGLIA_PIENO = 90        # percentuale di memoria e disco

PAGINA = """<!doctype html>
<html lang="it">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#161616">
<meta http-equiv="refresh" content="30">
<title>Raspberry</title>
<link rel="stylesheet" href="/static/stile.css">
<script src="/static/vista.js"></script>
<style>
  .misure { padding: 0 1rem; display: grid; gap: .625rem; }
  .misura { padding: .75rem 1rem; background: #161616a6; border: 1px solid #ffffff1f; border-radius: .375rem; }
  .riga { display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; }
  .riga b { font-size: 1.5rem; font-variant-numeric: tabular-nums; white-space: nowrap; }
  .barra { height: .5rem; margin: .5rem 0; background: #ffffff2e; border-radius: .25rem; overflow: hidden; }
  .barra i { display: block; height: 100%; background: var(--giallo); }
  .misura small { color: #d2d1c9; font-size: .9375rem; }
  .allarme b, .testata .allarme { color: var(--rosso); }
  .allarme .barra i { background: var(--rosso); }
</style>
<div class="sfondo"></div>
<header class="testata">
  <a class="indietro" href="/">← Home</a>
  <h1>Raspberry</h1>
  <p{% if avvisi %} class="allarme"{% endif %}>{{ stato }}</p>
</header>
<main class="misure">
{% for m in misure %}
  <section class="misura{% if m.allarme %} allarme{% endif %}">
    <div class="riga"><span>{{ m.nome }}</span><b>{{ m.valore }}</b></div>
    {% if m.percento is not none %}<div class="barra"><i style="width: {{ m.percento }}%"></i></div>{% endif %}
    {% if m.nota %}<small>{{ m.nota }}</small>{% endif %}
  </section>
{% endfor %}
</main>
</html>"""


def numero(n):
    return f"{n:.1f}".replace(".", ",")


def temperatura():
    try:
        return round(int(Path("/sys/class/thermal/thermal_zone0/temp").read_text()) / 1000)
    except (OSError, ValueError):
        return None


def memoria():
    """Percentuale usata, MB liberi, MB totali."""
    righe = Path("/proc/meminfo").read_text().splitlines()
    kb = {r.split(":")[0]: int(r.split()[1]) for r in righe}
    libera, totale = kb["MemAvailable"], kb["MemTotal"]
    return round(100 * (totale - libera) / totale), libera // 1024, totale // 1024


def disco():
    """Percentuale usata, GB liberi, GB totali."""
    uso = shutil.disk_usage("/")
    return round(100 * uso.used / (uso.used + uso.free)), uso.free / 1e9, uso.total / 1e9


def processore():
    """Percentuale di lavoro, misurata per un terzo di secondo."""
    def leggi():
        valori = [int(v) for v in Path("/proc/stat").read_text().splitlines()[0].split()[1:9]]
        return sum(valori), valori[3] + valori[4]
    totale1, fermo1 = leggi()
    time.sleep(0.3)
    totale2, fermo2 = leggi()
    return max(0, min(100, round(100 * (1 - (fermo2 - fermo1) / max(1, totale2 - totale1)))))


def acceso_da():
    minuti = int(float(Path("/proc/uptime").read_text().split()[0]) // 60)
    giorni, ore, minuti = minuti // 1440, minuti % 1440 // 60, minuti % 60
    if giorni:
        return f"{giorni} g {ore} h"
    return f"{ore} h {minuti} min" if ore else f"{minuti} min"


def controlla(gradi, ram, sd):
    avvisi = []
    if gradi is not None and gradi >= SOGLIA_TEMPERATURA:
        avvisi.append("temperatura")
    if ram >= SOGLIA_PIENO:
        avvisi.append("memoria")
    if sd >= SOGLIA_PIENO:
        avvisi.append("disco")
    return avvisi, "Da controllare: " + ", ".join(avvisi) if avvisi else "Tutto bene"


def riassunto():
    gradi, ram = temperatura(), memoria()[0]
    avvisi, stato = controlla(gradi, ram, disco()[0])
    if avvisi:
        return stato
    parti = [stato] + ([f"{gradi} °C"] if gradi is not None else []) + [f"memoria {ram}%"]
    return " · ".join(parti)


@bp.get("/")
def pagina():
    gradi, (ram, ram_libera, ram_totale), (sd, sd_libero, sd_totale) = temperatura(), memoria(), disco()
    avvisi, stato = controlla(gradi, ram, sd)

    def misura(nome, valore, percento=None, nota="", chiave=None):
        return {"nome": nome, "valore": valore, "percento": percento, "nota": nota, "allarme": chiave in avvisi}

    return render_template_string(PAGINA, stato=stato, avvisi=avvisi, misure=[
        misura("Memoria", f"{ram}%", ram, f"{ram_libera} MB liberi su {ram_totale}", "memoria"),
        misura("Disco", f"{sd}%", sd, f"{numero(sd_libero)} GB liberi su {numero(sd_totale)}", "disco"),
        misura("Temperatura", "–" if gradi is None else f"{gradi} °C",
               nota="Non disponibile" if gradi is None else "", chiave="temperatura"),
        misura("Processore", f"{(cpu := processore())}%", cpu),
        misura("Acceso da", acceso_da()),
    ])
