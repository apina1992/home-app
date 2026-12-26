"""Home App: apre la porta 8060, mostra la home e carica le sottoapp.

Una sottoapp è una cartella accanto a questo file con dentro `pagina.py`, che contiene:
  TITOLO       il nome mostrato nella home
  bp           un Blueprint di Flask con le sue pagine
  riassunto()  facoltativa: una riga di testo da mostrare nel suo box
"""
import importlib.util
import sys
from datetime import date
from pathlib import Path

from flask import Flask, render_template_string

CARTELLA = Path(__file__).resolve().parent
GIORNI = "lunedì martedì mercoledì giovedì venerdì sabato domenica".split()
MESI = ("gennaio febbraio marzo aprile maggio giugno luglio agosto "
        "settembre ottobre novembre dicembre").split()

HOME = """<!doctype html>
<html lang="it">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#161616">
<title>Casa</title>
<link rel="stylesheet" href="/static/stile.css">
<script src="/static/vista.js"></script>
<body class="home">
<div class="sfondo"></div>
<header class="testata">
  <h1>Benvenuti a casa</h1>
  <p>{{ oggi }}</p>
</header>
<main class="griglia">
{% for b in blocchi %}
  {% if b.link %}
  <a class="box" href="{{ b.link }}"><strong>{{ b.titolo }}</strong><span>{{ b.testo }}</span></a>
  {% else %}
  <div class="box rotto"><strong>{{ b.titolo }}</strong><span>{{ b.testo }}</span></div>
  {% endif %}
{% else %}
  <p class="vuoto">Non c'è ancora nessuna sottoapp.</p>
{% endfor %}
</main>
<script>
  // Il titolo svanisce scorrendo, così non copre il quadro (nella vista PC è di lato).
  const testata = document.querySelector(".testata");
  addEventListener("scroll", () => { 
    const pc = document.documentElement.classList.contains("pc");
    testata.style.opacity = pc ? 1 : Math.max(0, 1 - scrollY / 90);
  }, { passive: true });
</script>
</html>"""

app = Flask(__name__)
sottoapp = {}  # nome della cartella -> modulo caricato, oppure None se è rotto


def carica(file):
    nome = file.parent.name
    nome_modulo = f"sottoapp_{nome}"
    spec = importlib.util.spec_from_file_location(
        nome_modulo, file, submodule_search_locations=[str(file.parent)])
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome_modulo] = modulo
    spec.loader.exec_module(modulo)
    modulo.TITOLO  # se manca, la sottoapp è considerata rotta
    app.register_blueprint(modulo.bp, name=nome, url_prefix=f"/{nome}")
    return modulo


for file in sorted(CARTELLA.glob("*/pagina.py")):
    try:
        sottoapp[file.parent.name] = carica(file)
    except (Exception, SystemExit):
        app.logger.exception("Sottoapp '%s' non caricata", file.parent.name)
        sottoapp[file.parent.name] = None


def blocco(nome, modulo):
    if modulo is None:
        return {"titolo": nome, "testo": "Non disponibile", "link": None}
    testo = ""
    if hasattr(modulo, "riassunto"):
        try:
            testo = str(modulo.riassunto())
        except (Exception, SystemExit):
            app.logger.exception("Riassunto di '%s' non riuscito", nome)
            testo = "Informazioni non disponibili"
    return {"titolo": modulo.TITOLO, "testo": testo, "link": f"/{nome}/"}


@app.get("/")
def home():
    d = date.today()
    oggi = f"{GIORNI[d.weekday()]} {d.day} {MESI[d.month - 1]} {d.year}".capitalize()
    return render_template_string(
        HOME, oggi=oggi, blocchi=[blocco(n, m) for n, m in sottoapp.items()])


@app.errorhandler(500)
def errore(_):
    return ('<!doctype html><html lang="it"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>Errore</title><link rel="stylesheet" href="/static/stile.css"><script src="/static/vista.js"></script>'
            '<div class="sfondo"></div><header class="testata"><a class="indietro" href="/">← Home</a>'
            '<h1>Questa pagina ha un problema</h1></header></html>'), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8060)
