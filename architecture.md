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
un `http.server` di prova sulla 8050 (dati i comandi per spegnerlo).

## L'app
- Flask, porta **8060**, in ascolto solo su IPv4 (`0.0.0.0`).
- Codice in `~/Documents/home-app`, dati in `~/home-app-data`.
- Flask si installa nell'ambiente Python già presente sul Pi (percorso da annotare qui) e l'app si avvia con il `python` di quell'ambiente.
- L'ambiente deve stare **fuori** da `~/Documents/home-app`, perché a ogni rilascio quella cartella viene sostituita.
- Nessun login: la apre chi è sul Wi-Fi di casa o nella VPN.
- Da fuori si entra solo con WireGuard: l'app non va esposta sul router.

## Rilascio
Il Raspberry non è collegato a Git: si porta uno zip a mano. Versioni numerate: l'ultima è la **v6**, la prossima è la v7.

1. Dal repository, dopo il commit, si crea lo zip (senza gli MD):
   `git archive --format=zip --prefix=home-app/ -o home-app-vN.zip HEAD -- . ':!*.md' ':!.gitignore'`
2. Si carica lo zip su Google Drive, nella cartella `Raspberry`. Dal Pi si scarica subito con
   `rclone copy -P "drive:Raspberry/home-app-vN.zip" ~`
3. `bash ~/Documents/home-app/aggiorna.sh ~/home-app-vN.zip`

`aggiorna.sh` mette la versione attuale in `~/Documents/home-app-vecchia`, installa la nuova e controlla che la home risponda;
se non risponde, rimette quella di prima. I dati sono in `~/home-app-data` e non si toccano.

La prima volta, con l'ambiente Python attivo: `bash ~/Documents/home-app/installa.sh`. Crea il servizio systemd `home-app`,
che parte all'accensione e si riavvia da solo se l'app si ferma. Messaggi: `journalctl -u home-app -n 30`.

## Cartelle
```
home-app/
├── plan.md, architecture.md, prompt-settimanale.md
├── app.py            # apre la porta, mostra la home, carica le sottoapp
├── installa.sh       # avvio automatico, una volta sola
├── aggiorna.sh       # installa un nuovo zip
├── controlla.py      # verifica che la home risponda
├── static/
│   ├── stile.css     # aspetto comune
│   ├── vista.js      # pulsante vista telefono / vista PC
│   └── sfondi/       # immagini di testata
└── raspberry/        # una sottoapp
    └── pagina.py
```
Ogni cartella può avere una `scheda.md` con le decisioni sulla pagina: non finisce nello zip.

## Sottoapp indipendenti
Una sottoapp è una cartella con un file `pagina.py`, che contiene:
- `TITOLO`: il nome mostrato nella home;
- `bp`: un Blueprint di Flask con le sue pagine, raggiungibili su `/<cartella>/`;
- `riassunto()`, facoltativa: una riga di testo da mostrare nel suo box.

Regole:
- Per aggiungerla o toglierla basta la cartella, poi si riavvia l'app.
- Se non si carica, la home la mostra come "Non disponibile". Se si rompe una pagina, dà errore solo quella.
- Non usa mai il codice di un'altra sottoapp. Per usare altri file della sua cartella: `from .altro import cosa`.
- I suoi dati stanno in `~/home-app-data/<cartella>/`.
- `riassunto()` deve essere veloce: chi scarica dati da internet lo fa con uno script lanciato da cron.
- Limite: girano tutte nello stesso programma, quindi una che esaurisce la memoria può fermare anche le altre.

## Aspetto
- Si progetta **sempre prima per il telefono**: si controlla a 320 e 390 pixel di larghezza.
- Tema scuro con accento giallo: colori e classi comuni in `static/stile.css`.
- Due viste: telefono (predefinita, anche su PC) e PC. Il pulsante in alto a destra le scambia e la scelta resta sul dispositivo.
  Ogni pagina lo ottiene con `<script src="/static/vista.js"></script>` dopo il foglio di stile.
- Nella home l'immagine è ferma in alto e i box, **uno per riga**, le scorrono sopra.
- Le altre pagine iniziano con `<div class="sfondo"></div>`: sfondo fermo a tutto schermo, uguale per tutte.

| Sfondo in `static/sfondi/` | Uso |
|---|---|
| `home.jpg` | home, in entrambe le viste (tenuto solo il quadro più in alto) |
| `pagine-telefono.jpg` | tutte le altre pagine, vista telefono |
| `pagine.jpg` | tutte le altre pagine, vista PC |
| `casa.jpg`, `neutro-2.jpg` | di riserva |

## Sottoapp presenti
- `raspberry`: stato generale, memoria, disco, temperatura, processore, tempo di accensione.
