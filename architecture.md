# Architettura — Home Hub

> Descrive **com'è fatta** l'app. Va letto insieme a `plan.md` prima di toccare il codice,
> e aggiornato ogni volta che la struttura cambia. Se codice e documento non coincidono, va corretto il documento.
>
> **Stato:** ambiente verificato (Fase 0); la struttura del codice sarà confermata con la Fase 1.

## Ambiente

Verificato il 2026-12-13 sul Raspberry.

| Voce | Valore |
|---|---|
| Hardware | Raspberry Pi 2, armv7l (32 bit), 920 MB di RAM più 920 MB di swap |
| Sistema | Raspbian GNU/Linux 13 (trixie) |
| Disco | microSD da 14 GB (7,1 GB liberi a dicembre 2026) |
| Python | 3.13.5 |
| Pacchetti verificati sul Pi | dash 4.4.0, plotly 6.8.0, pandas 3.0.3, numpy 2.5.1, Flask 3.1.3 |
| Indice pacchetti | piwheels (in `/etc/pip.conf`), con pacchetti già compilati per ARMv7 |
| git | 2.47.3 |
| Framework | Dash (con Dash Pages) |
| Database | SQLite, un file per modulo |
| Porta | **8060** |
| Indirizzi del Pi | `192.168.1.63` in casa, `10.8.0.1` dalla VPN |
| Accesso remoto | WireGuard **sul Raspberry** (rete VPN `10.8.0.x`) |
| RAM di Dash | mini app Dash: 36 MB (misurato); con pandas e dati prevedere 100–150 MB |
| Avvio | servizio systemd |
| Deploy | `git pull` sul Raspberry, poi riavvio del servizio |
| Backup dati | Google Drive (già attivo) |
| Percorsi sul Pi | codice in `~/home-app`, ambiente Python in `~/home-app/.venv`, dati in `~/home-app-data` |

### Cos'altro gira sul Raspberry

| Cosa | Dove | Note |
|---|---|---|
| SSH | porta 22 | |
| Desktop remoto (RDP) | porta 3389 | |
| rpcbind | porta 111 | servizio di sistema |
| `python3 -m http.server 8050` | porta 8050, cartella `/tmp/prova` | sembra una prova lanciata a mano; da spegnere se non serve |
| Script di borsa | `~/Documents/CodiciBanca`, ambiente `miaenv` | cron: `scarica_eod_twelvedata.py` alle 6, `report_borsa.py` alle 9, martedì–sabato |

L'app ha un **ambiente Python suo** (`.venv`), separato da `miaenv`, così aggiornare l'una non rompe l'altra.

## Struttura delle cartelle

```
home-app/
├── app.py               # punto di avvio: crea l'app, carica i moduli, applica il login
├── config.py            # impostazioni: porta, percorsi, lettura del file .env
├── core/                # parti comuni a tutti i moduli
│   ├── registry.py      # trova e registra i moduli in modules/
│   ├── safe.py          # protezione degli errori per layout e callback
│   ├── auth.py          # login unico
│   ├── db.py            # aiuto per aprire il database SQLite di un modulo
│   └── components.py    # componenti grafici condivisi (card, header…)
├── assets/              # CSS del tema (Dash lo carica da solo)
├── modules/
│   ├── _template/       # modulo vuoto da copiare
│   └── <nome_modulo>/
│       ├── __init__.py  # MODULE_INFO: nome, icona, percorso, ordine, attivo sì/no
│       ├── layout.py    # funzione layout()
│       ├── callbacks.py # callback del modulo
│       ├── data.py      # lettura e scrittura del suo dataset
│       └── README.md    # cosa fa il modulo, dataset, dipendenze
├── workers/             # processi in background (sensori, dispositivi), uno per file
├── deploy/              # file del servizio systemd e istruzioni
├── .env.example         # esempio delle variabili (utente, password); il .env vero non va su git
├── requirements.txt
├── plan.md
├── architecture.md
└── prompt-settimanale.md
```

I dati **non** stanno nel repository, ma in una cartella separata sul Raspberry (es. `~/home-app-data/<modulo>/`),
il cui percorso è definito in `.env`.

## Il contratto di un modulo

Ogni modulo è una cartella in `modules/` che espone:

- `MODULE_INFO` in `__init__.py`:
  `{"nome": "Stato sistema", "percorso": "/sistema", "icona": "…", "ordine": 10, "attivo": True}`
- `layout()` in `layout.py`, che restituisce il layout della pagina
- `register_callbacks(app)` in `callbacks.py`

Regole:
- un modulo **non importa mai** da un altro modulo, solo da `core/`;
- ogni modulo ha il suo dataset e il suo database;
- un modulo nuovo si crea copiando `_template/`, senza toccare il resto dell'app.

## Isolamento degli errori

L'obiettivo è che se un modulo si rompe, il resto dell'app continui a funzionare.

1. **All'avvio**: `registry.py` importa ogni modulo dentro un try/except. Se l'import fallisce, il modulo viene
   segnato "in errore", l'errore va nel log e l'app parte lo stesso.
2. **Nel layout**: `layout()` viene chiamato attraverso `safe.py`. Se va in errore, compare una card
   "Modulo non disponibile" al posto della pagina.
3. **Nelle callback**: un decoratore di `safe.py` intercetta le eccezioni, le scrive nel log e mostra un messaggio
   nel modulo invece di bloccare la pagina.
4. **Lavori in background**: tutto ciò che interroga sensori o dispositivi gira in `workers/`, come processo
   separato (servizio systemd a parte). Scrive i risultati nel database del modulo e l'app li legge soltanto.
   Se un worker si blocca, l'app non ne risente.
5. **Pagina Stato moduli**: elenca i moduli, quelli in errore e l'ultimo errore di ciascuno.

## Sicurezza di rete

- Dall'esterno si entra **solo** tramite WireGuard. Nessuna porta dell'app va aperta sul router.
- Il Pi ha anche un indirizzo **IPv6 pubblico**: l'app deve ascoltare solo su IPv4 (`0.0.0.0`), mai su `::`,
  per non rischiare di essere raggiungibile da internet se il firewall IPv6 del router lascia passare.
- In casa l'app è raggiungibile da tutti quelli sul Wi-Fi, quindi il login è obbligatorio.
- Indirizzi: `http://192.168.1.63:8060` in casa, `http://10.8.0.1:8060` dalla VPN.

## Login

Un solo utente e una password, uguali per tutti in casa, per tenere fuori chi usa il Wi-Fi di casa.
Le credenziali stanno nel file `.env` sul Raspberry, mai su GitHub.
Implementazione proposta: `dash-auth` (Basic Auth), da installare e provare in Fase 1.

## Interfaccia

- Mobile first: telefono e tablet.
- Tema scuro: fondo nero e grigio, testo e linee bianche, stile moderno e minimale.
- Home con un link (card) per ogni modulo attivo, generati in automatico dal registro.
- Testi in italiano.

## Uso del Raspberry

Il Raspberry è **dedicato** a questo progetto: tutta la RAM, la CPU e il disco sono per l'app e per ciò che le è collegato
(worker, sensori, script di borsa che entreranno nell'app). Allo stesso tempo, i suoi limiti sono **rigidi**:
non si aggiunge nulla che richieda più RAM o disco di quanti ce ne siano. Prima di ogni nuova dipendenza o servizio
va stimato quanto consuma, e se non ci sta si cerca un'alternativa più leggera.

Riferimento: 920 MB di RAM, circa 590 MB disponibili a dicembre 2026; 7,1 GB liberi su disco.

## Vincoli dovuti al Pi 2

- Un solo processo per l'app web, pochi thread.
- Niente librerie pesanti (niente machine learning, niente browser headless).
- Grafici leggeri: pochi punti, dati aggregati prima di disegnarli.
- Verificare che ogni nuova dipendenza abbia pacchetti per ARMv7 (piwheels).

## Moduli presenti

| Modulo | Percorso | Stato | Dataset |
|---|---|---|---|
| *(nessuno ancora)* | | | |
