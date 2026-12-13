# Architettura — Home App

> Com'è fatta l'app. Si legge con `plan.md` e si aggiorna quando la struttura cambia.

## Il Raspberry
| | |
|---|---|
| Modello | Raspberry Pi 2, 32 bit, 920 MB di RAM (circa 590 liberi) |
| Sistema | Raspbian 13 (trixie) |
| Python | 3.13.5 |
| Disco | SD da 14 GB, 7 GB liberi |
| Indirizzo | `192.168.1.63` in casa, `10.8.0.1` dalla VPN (WireGuard gira sul Pi) |
| Pacchetti | dash, plotly e pandas funzionano (piwheels già attivo) |

Già presenti: gli script di borsa in `~/Documents/CodiciBanca` (cron alle 6 e alle 9), desktop remoto sulla 3389,
un `http.server` di prova sulla 8050.

## L'app
- Dash, porta **8060**, in ascolto solo su IPv4 (`0.0.0.0`).
- Codice in `~/home-app`, ambiente Python in `~/home-app/.venv`, dati in `~/home-app-data`.
- Login: un utente e una password (dash-auth), scritti nel file `.env` sul Pi, mai su GitHub.
- Avvio automatico con un servizio systemd. Per aggiornare: `git pull` e riavvio.
- Da fuori si entra solo con WireGuard: nessuna porta aperta sul router.

## Cartelle
```
home-app/
├── app.py          # avvia l'app, trova i moduli, crea la home
├── assets/
│   └── style.css   # tema scuro
├── modules/
│   └── nome_modulo/
│       └── page.py # la pagina del modulo
├── .env.example
└── requirements.txt
```
Un modulo è una cartella in `modules/` con un file `page.py`. Se diventa grande, si divide in più file dentro la sua cartella.

## Moduli indipendenti
- `app.py` carica ogni modulo dentro un `try`: se un modulo ha un errore, viene saltato e la home lo mostra come "non disponibile".
- Un modulo non usa mai il codice di un altro modulo.
- Ogni modulo ha i suoi dati in `~/home-app-data/<modulo>/`.
- I lavori pianificati (es. scaricare dati) restano script lanciati da cron, come oggi.

## Moduli presenti
Nessuno, per ora.
