#!/bin/bash
# Aggiorna la Home App da uno zip. Se la versione nuova non parte, rimette quella di prima.
#   bash ~/Documents/home-app/aggiorna.sh ~/home-app-AAAA-MM-GG.zip
set -euo pipefail

ATTESA="${ATTESA:-60}"  # secondi concessi all'app per partire
nuova=""               # cartella temporanea, eliminata all'uscita

ferma() { echo "ERRORE: $1" >&2; exit 1; }

principale() {
  local cartella vecchia zip
  cartella="$(cd "$(dirname "$0")" && pwd)"
  vecchia="$cartella-vecchia"
  [ $# -eq 1 ] || ferma "indica lo zip, per esempio: bash $0 ~/home-app-2026-12-24.zip"
  zip="$(realpath "$1")"
  [ -f "$zip" ] || ferma "non trovo $zip"
  systemctl cat home-app >/dev/null 2>&1 || ferma "prima va lanciato installa.sh"

  # Si scompatta a parte: la versione in uso si tocca solo se lo zip è buono.
  nuova="$(mktemp -d "$cartella-nuova.XXXXXX")"
  trap '[ -z "$nuova" ] || rm -rf "$nuova"' EXIT
  python3 -m zipfile -e "$zip" "$nuova" || ferma "lo zip è rovinato o incompleto."
  [ -f "$nuova/home-app/app.py" ] && [ -f "$nuova/home-app/controlla.py" ] \
    || ferma "questo zip non contiene la Home App."

  cd /
  sudo systemctl stop home-app
  rm -rf "$vecchia"
  mv "$cartella" "$vecchia"
  mv "$nuova/home-app" "$cartella"
  sudo systemctl start home-app
  if python3 "$cartella/controlla.py" "$ATTESA"; then
    echo "Fatto: Home App aggiornata. La versione di prima è in $vecchia"
    return
  fi

  echo "La versione nuova non parte: rimetto quella di prima." >&2
  sudo systemctl stop home-app
  rm -rf "$cartella"
  mv "$vecchia" "$cartella"
  sudo systemctl start home-app
  python3 "$cartella/controlla.py" "$ATTESA" || ferma "non risponde nemmeno quella di prima: journalctl -u home-app -n 30"
  ferma "aggiornamento annullato, è attiva la versione di prima. Dettagli: journalctl -u home-app -n 50"
}

principale "$@"
