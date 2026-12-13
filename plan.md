# Piano — Home Hub (nome provvisorio)

> Questo file è la memoria del progetto: cosa è fatto, cosa viene dopo, le decisioni prese.
> Va letto **prima** del codice e aggiornato a ogni sessione di lavoro.

## Obiettivo

Un'app web personale (Python Dash) che gira sul Raspberry di casa e raccoglie in un solo posto
le "cose di casa": dati, dispositivi, sensori, calendario, finanze. Si usa da telefono e tablet,
anche fuori casa tramite WireGuard. Cresce un modulo alla volta, man mano che arrivano idee e dispositivi.

## Principi

- **Una cosa alla volta**: ogni sessione chiude un passo piccolo e funzionante.
- **Moduli indipendenti**: se un modulo si rompe, il resto dell'app continua a funzionare.
- **Raspberry dedicato, ma con limiti rigidi**: le risorse del Pi sono tutte per l'app e ciò che le è collegato,
  ma niente che richieda più RAM o disco di quanti ce ne siano (Pi 2: 920 MB di RAM, 32 bit).
- **Mobile first**: pensata per telefono e tablet.
- **Interfaccia in italiano**, con qualche termine inglese dove è naturale (es. "Home").
- **I dati restano sul Raspberry**: mai su GitHub.

## Prossimo passo approvato

**Giorno 1: scheletro e moduli isolati** (vedi "Roadmap a giorni").

## Fasi

### Fase 0: verifica specifiche ✅
Verifiche fatte il 2026-12-13 via SSH; i risultati sono in `architecture.md` → "Ambiente".
- [x] Versione di Python: **3.13.5** (non 3.12)
- [x] Sistema: Raspbian 13 (trixie), **32 bit** (armv7l)
- [x] RAM: 920 MB (circa 590 MB disponibili) più 920 MB di swap; disco: SD da 14 GB, 7,1 GB liberi
- [x] Dash, pandas, plotly e numpy **funzionano** sul Pi (già installati in `~/Documents/CodiciBanca/miaenv`)
- [x] piwheels già configurato in `/etc/pip.conf`
- [x] Porta per la nuova app: **8060**
- [ ] *(rimandato, non blocca)* Capire chi ha lanciato `python3 -m http.server 8050` (da `/tmp/prova`, sembra una prova) e spegnerlo se non serve
- [x] WireGuard gira **sul Raspberry** (indirizzo VPN `10.8.0.1`); in casa il Pi è `192.168.1.63`
- [x] RAM di una mini app Dash: **36 MB** (senza pandas). Margine ampio
- [x] Cartelle sul Raspberry: progetto in `~/home-app`, dati in `~/home-app-data`

## Roadmap a giorni

Un **giorno** = una sessione di lavoro (di solito quella del giovedì), che si chiude con una pull request funzionante.
Si fa un giorno alla volta, nell'ordine. Ogni giorno termina con una prova sul Raspberry.

### Parte A: l'app base (giorni 1–5)

**Giorno 1: scheletro e moduli isolati** ⏳
- [ ] Struttura delle cartelle come da `architecture.md`, `config.py`, `.env.example`, `requirements.txt` minimo
- [ ] `app.py` con Dash Pages, in ascolto su `0.0.0.0:8060` (solo IPv4)
- [ ] Registro automatico dei moduli: la home crea i link da sola leggendo `modules/`
- [ ] Protezione degli errori su import, layout e callback (`core/safe.py`)
- [ ] Modulo `_template` e un modulo di prova volutamente rotto, per dimostrare che il resto non si pianta
- Prova: l'app parte in locale, la home mostra i moduli, quello rotto mostra "Modulo non disponibile"

**Giorno 2: sul Raspberry, con login**
- [ ] Login unico con `dash-auth` (utente e password nel `.env` sul Pi)
- [ ] Ambiente Python dell'app (`~/home-app/.venv`), separato da `miaenv`
- [ ] Servizio systemd `home-app` (riavvio automatico se si blocca, limite di memoria)
- [ ] Script `deploy/aggiorna.sh`: `git pull`, installazione delle dipendenze, riavvio del servizio
- [ ] Prima installazione sul Pi, guidata passo passo
- Prova: dal telefono, con WireGuard acceso, `http://10.8.0.1:8060` chiede la password e mostra la home

**Giorno 3: aspetto e navigazione mobile**
- [ ] Tema scuro: nero e grigio, testo e linee bianche, stile moderno e minimale (solo CSS, niente librerie pesanti)
- [ ] Home a card, menu comodo con il pollice, componenti comuni in `core/components.py`
- [ ] Pagina **Stato moduli**: quali moduli sono attivi e quali in errore, con l'ultimo errore
- Prova: sul telefono la home è leggibile e comoda senza zoom

**Giorno 4: modulo "Stato sistema"**
- [ ] CPU, temperatura, RAM, disco, uptime, letti direttamente dal sistema (`/proc`, `/sys`) senza nuove dipendenze
- [ ] Stato dei servizi collegati: l'app, WireGuard, gli script di borsa (esito dell'ultima esecuzione)
- [ ] Aggiornamento automatico ogni 30–60 secondi, non di più, per non pesare sul Pi
- Prova: il modulo mostra i valori reali del Pi

**Giorno 5: dati, log e manutenzione**
- [ ] `core/db.py`: un database SQLite per modulo in `~/home-app-data/<modulo>/`, con le regole per creare e aggiornare le tabelle
- [ ] Log con rotazione e dimensione massima, per non riempire la SD
- [ ] Guida "Come creare un modulo nuovo" (nel README di `_template`)
- [ ] Verificare che il backup su Google Drive includa `~/home-app-data`
- [ ] Revisione: RAM usata dall'app, pulizia del codice, documenti allineati
- Prova: la base è finita e stabile

### Parte B: integrare l'app di economia (giorni 6–8)

**Giorno 6: analisi e trasloco dei dati**
- [ ] Portare nel repository il codice di `~/Documents/CodiciBanca` (senza dati e senza chiavi: la chiave Twelve Data va nel `.env`)
- [ ] Capire cosa fanno `scarica_eod_twelvedata.py` e `report_borsa.py`, quali dataset usano e come si legge oggi il report
- [ ] Modulo `economia` vuoto; lo scaricamento dei dati diventa un worker in `workers/` con i dati in `~/home-app-data/economia/`
- Prova: i dati si scaricano nella nuova posizione, in parallelo al sistema vecchio

**Giorno 7: il report dentro l'app**
- [ ] Le pagine del report di borsa nel modulo `economia`, con grafici leggeri adatti al telefono
- [ ] Stesse informazioni della versione vecchia, da confrontare fianco a fianco
- Prova: il modulo mostra gli stessi risultati del report vecchio

**Giorno 8: miglioramenti e spegnimento del vecchio**
- [ ] Miglioramenti decisi insieme dopo qualche giorno di uso
- [ ] Spegnere la versione vecchia: togliere le righe da `crontab`, fermare `http.server`, archiviare `~/Documents/CodiciBanca`
- [ ] Verificare la RAM liberata e aggiornare i documenti
- Prova: tutto passa dalla nuova app, niente gira più dal sistema vecchio

### Parte C: cose nuove e più complesse (dal giorno 9)
Si sceglie insieme dal backlog qui sotto, un modulo alla volta, quando servono o quando arriva l'hardware.

### Backlog (ordine indicativo, da rivedere insieme)
Già in roadmap: **economia e borsa** (giorni 6–8). Script oggi in `~/Documents/CodiciBanca`:
`scarica_eod_twelvedata.py` alle 6 e `report_borsa.py` alle 9, dal martedì al sabato, via cron, con l'ambiente `miaenv`.

1. **Finanze personali**: spese e entrate, import del CSV della banca, categorie e grafici
2. **Calendario**: impegni e date importanti. Da decidere: solo locale o sincronizzato (Google/iCloud)
3. **Meteo e ambiente**: meteo da API e, quando arriva, un sensore di temperatura e umidità sul Raspberry
4. **Consumi energetici**: quando ci sarà una presa smart o un contatore leggibile
5. **Rete e dispositivi di casa**: robot aspirapolvere e altri dispositivi smart (vedi punti aperti)
6. *Forse*: libri, film e serie
7. *Idee parcheggiate*: spesa e dispensa, spese di casa, scadenze e documenti, ricette, piante, archivio file, diario

Ogni modulo avrà il suo dataset, progettato in base allo scopo quando lo si affronta.

## Punti aperti
- **Nome dell'app**: da scegliere (per ora "Home Hub").
- **Robot e Home Assistant**: Home Assistant non supporta più i sistemi a 32 bit. Quando si arriva a questo step
  bisogna capire se il Pi 2 basta (integrazione diretta in Python) o se serve un Raspberry più nuovo.
- **Calendario**: locale o sincronizzato?
- **Report di borsa vecchio**: come lo si guarda oggi (file HTML, email, altro)? Da chiarire al giorno 6.
- **Backup**: già gestito su Google Drive. Verificare che includa la cartella dei dati dell'app.

- **Liberare risorse**: sul Pi girano anche desktop remoto (RDP, porta 3389) e forse un desktop grafico, che occupano RAM.
  Se non servono più, spegnerli lascia più spazio all'app. Da decidere insieme, senza fretta.

## Dispositivi e hardware
| Cosa | Stato | Note |
|---|---|---|
| Raspberry Pi 2 | ✅ in uso | 920 MB RAM, 32 bit, Raspbian 13, Python 3.13.5, SSH ok |
| Robot aspirapolvere | da definire | marca e modello da annotare |
| Sensore temperatura/umidità | da comprare | |
| Presa smart / contatore | da comprare | |

## Registro delle sessioni
Una riga per sessione, la più recente in alto: data, cosa si è fatto, cosa si è deciso.

- **2026-12-13**: Definita la roadmap: giorni 1–5 app base, giorni 6–8 integrazione dell'app di economia, poi cose nuove.

- **2026-12-13**: Fase 0 chiusa. WireGuard è sul Pi (10.8.0.1), mini app Dash a 36 MB di RAM. Prima: fase 0: verificati sistema, Python, RAM, disco, porte, pacchetti. Scoperto che sulla 8050
  gira solo un `http.server` di prova (non Dash) e che gli script di borsa girano via cron.
- **2026-12-13**: Brainstorming iniziale. Definiti obiettivi, principi e fasi. Creati `plan.md`, `architecture.md`
  e `prompt-settimanale.md`. Prossimo passo: Fase 0.
