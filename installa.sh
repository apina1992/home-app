#!/bin/bash
# Avvio automatico della Home App. Si lancia una volta sola, con l'ambiente Python attivo:
#   bash ~/Documents/home-app/installa.sh
set -euo pipefail
CARTELLA="$(cd "$(dirname "$0")" && pwd)"

ferma() { echo "ERRORE: $1" >&2; exit 1; }

[ "$(id -u)" -ne 0 ] || ferma "lancialo senza sudo: la password la chiede lui quando serve."
[ -n "${VIRTUAL_ENV:-}" ] || ferma "l'ambiente Python non è attivo. Attivalo e riprova."
case "$VIRTUAL_ENV/" in
  "$CARTELLA"/*) ferma "l'ambiente è dentro $CARTELLA e si perderebbe agli aggiornamenti. Va creato fuori." ;;
esac
PYTHON="$VIRTUAL_ENV/bin/python"
"$PYTHON" -c "import flask" 2>/dev/null || ferma "manca Flask. Esegui: python -m pip install flask"

if ! systemctl is-active --quiet home-app && "$PYTHON" "$CARTELLA/controlla.py" 1; then
  ferma "l'app è già accesa in un terminale. Fermala con Ctrl+C e riprova."
fi

sudo tee /etc/systemd/system/home-app.service >/dev/null <<FINE
[Unit]
Description=Home App
After=network.target

[Service]
User=$(id -un)
WorkingDirectory=$CARTELLA
ExecStart="$PYTHON" "$CARTELLA/app.py"
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
FINE
sudo systemctl daemon-reload
sudo systemctl enable home-app
sudo systemctl restart home-app

"$PYTHON" "$CARTELLA/controlla.py" 60 || ferma "l'app non risponde. Guarda i messaggi con: journalctl -u home-app -n 30"
echo "Fatto: la Home App è accesa e partirà da sola a ogni avvio del Raspberry."
