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
- **Leggero**: deve girare bene su un Raspberry Pi 2 (1 GB di RAM, 32 bit).
- **Mobile first**: pensata per telefono e tablet.
- **Interfaccia in italiano**, con qualche termine inglese dove è naturale (es. "Home").
- **I dati restano sul Raspberry**: mai su GitHub.

## Prossimo passo approvato

**Fase 0: verifica delle specifiche del Raspberry** (vedi sotto). Nessun codice dell'app prima di averla chiusa.

## Fasi

### Fase 0: verifica specifiche ⏳
Da fare sul Raspberry. Claude prepara uno script di controllo, Alessia lo lancia e incolla l'output.
- [ ] Versione di Python (si pensa 3.12, da verificare)
- [ ] Sistema operativo e architettura (`uname -a`, `/etc/os-release`): 32 o 64 bit
- [ ] RAM libera e spazio su disco
- [ ] Verificare che `dash`, `pandas` e `plotly` si installino (piwheels per ARMv7) e quanta RAM usano
- [ ] Porta per la nuova app: **8060** proposta (la **8050** è già occupata dall'app delle analisi economiche)
- [ ] Verificare che l'app sia raggiungibile via WireGuard dal telefono
- [ ] Decidere dove sta il progetto sul Raspberry (es. `~/home-hub`) e dove stanno i dati (es. `~/home-hub-data`)

### Fase 1: scheletro modulare
- [ ] Struttura delle cartelle come da `architecture.md`
- [ ] Registro automatico dei moduli: la home crea i link da sola
- [ ] Protezione degli errori per modulo ("modulo non disponibile" invece del crash)
- [ ] Login unico (un utente e una password, in un file `.env` non versionato)
- [ ] Modulo `_template` da copiare per i moduli nuovi
- [ ] Primo modulo vero: **Stato sistema** (CPU, temperatura, RAM, disco, uptime)
- [ ] Pagina **Stato moduli**: quali moduli funzionano e quali sono in errore
- [ ] Servizio systemd e istruzioni di deploy (`git pull` più riavvio)

### Fase 2: layout
- [ ] Tema scuro moderno: nero e grigio, testo e linee bianche
- [ ] Mobile first: navigazione comoda con il pollice, card, niente tabelle larghe
- [ ] Rifinitura della home

### Backlog (ordine indicativo, da rivedere insieme)
1. **Finanze personali**: migrare dentro l'app il programma che oggi gira sulla porta 8050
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
- **Backup**: già gestito su Google Drive. Verificare che includa la cartella dei dati dell'app.

## Dispositivi e hardware
| Cosa | Stato | Note |
|---|---|---|
| Raspberry Pi 2 | ✅ in uso | 1 GB RAM, 32 bit, SSH ok, WireGuard ok |
| Robot aspirapolvere | da definire | marca e modello da annotare |
| Sensore temperatura/umidità | da comprare | |
| Presa smart / contatore | da comprare | |

## Registro delle sessioni
Una riga per sessione, la più recente in alto: data, cosa si è fatto, cosa si è deciso.

- **2026-12-13**: Brainstorming iniziale. Definiti obiettivi, principi e fasi. Creati `plan.md`, `architecture.md`
  e `prompt-settimanale.md`. Prossimo passo: Fase 0.
