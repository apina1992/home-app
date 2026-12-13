# Architettura — Home Hub

> Descrive **com'è fatta** l'app. Va letto insieme a `plan.md` prima di toccare il codice,
> e aggiornato ogni volta che la struttura cambia. Se codice e documento non coincidono, va corretto il documento.
>
> **Stato: bozza.** Sarà confermata o corretta alla fine della Fase 0, dopo la verifica del Raspberry.

## Ambiente

| Voce | Valore |
|---|---|
| Hardware | Raspberry Pi 2: ARMv7 a 32 bit, 1 GB di RAM |
| Python | 3.12 (da verificare) |
| Framework | Dash (con Dash Pages) |
| Database | SQLite, un file per modulo |
| Porta | 8060 (la 8050 è occupata dall'app delle analisi economiche) |
| Accesso remoto | WireGuard verso la rete di casa |
| Avvio | servizio systemd |
| Deploy | `git pull` sul Raspberry, poi riavvio del servizio |
| Backup dati | Google Drive (già attivo) |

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

## Login

Un solo utente e una password, uguali per tutti in casa, per tenere fuori chi usa il Wi-Fi di casa.
Le credenziali stanno nel file `.env` sul Raspberry, mai su GitHub.
Implementazione proposta: `dash-auth` (Basic Auth), da verificare in Fase 0.

## Interfaccia

- Mobile first: telefono e tablet.
- Tema scuro: fondo nero e grigio, testo e linee bianche, stile moderno e minimale.
- Home con un link (card) per ogni modulo attivo, generati in automatico dal registro.
- Testi in italiano.

## Vincoli dovuti al Pi 2

- Un solo processo per l'app web, pochi thread.
- Niente librerie pesanti (niente machine learning, niente browser headless).
- Grafici leggeri: pochi punti, dati aggregati prima di disegnarli.
- Verificare che ogni nuova dipendenza abbia pacchetti per ARMv7 (piwheels).

## Moduli presenti

| Modulo | Percorso | Stato | Dataset |
|---|---|---|---|
| *(nessuno ancora)* | | | |
