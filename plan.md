# Piano — Home App

> La memoria del progetto. Si legge prima del codice e si aggiorna a fine sessione.

## Obiettivo
Un'app Flask sul Raspberry di casa che raccoglie in un solo posto le cose di casa.
Si usa da telefono e tablet, anche da fuori con WireGuard. Cresce un pezzo alla volta.

## Regole
- Una cosa alla volta, sempre la soluzione **più semplice** che funziona.
- Ogni sottoapp è una cartella a sé: se si rompe o si toglie, il resto funziona.
- Il Raspberry è tutto per l'app, ma è piccolo: niente di pesante.
- Pensata per il telefono, in italiano.
- La usiamo in due: niente login nell'app, si entra dal Wi-Fi di casa o con WireGuard.
- I dati restano sul Raspberry, mai su GitHub.

## Pagina aperta
**Lavoro Futuro** (`lavoro_futuro/scheda.md`)

## Prossimo passo
Decidere insieme cosa mostra la pagina e quando si può dire finita. Poi la prima versione semplice.

## Come si lavora
- Una sessione ogni giovedì alle 11:10, con le istruzioni di `prompt-settimanale.md`. Un solo passo per sessione.
- **Una pagina aperta alla volta**: la sceglie l'utente e si finisce prima di aprirne un'altra. È finita quando lo dice l'utente.
- Ogni pagina ha una `scheda.md` nella sua cartella: cosa mostra, da dove prende i dati, quando è finita, decisioni prese.
- Ogni passo: pull request su Git, zip su Drive, prova sul Raspberry, approvazione. In `main` c'è solo ciò che funziona sul Pi.

## Fatto
- **Base**: home, vista telefono e vista PC, servizio sempre acceso, aggiornamento da zip (`aggiorna.sh`, ancora da usare la prima volta sul Pi).
- **Raspberry**: stato, memoria, disco, temperatura, processore.

## Pagine da fare
L'ordine lo sceglie l'utente.
- **Casa**: contenuti da decidere.
- **Analisi Mercato**: può riusare gli script di borsa di `~/Documents/CodiciBanca` e il report di oggi; alla fine si spengono le vecchie righe di crontab.

La prima pagina che salva dati definisce anche dove stanno (`~/home-app-data/<cartella>/`) e il backup fuori dalla SD.

## Idee per dopo
Finanze personali, calendario, meteo e sensori, consumi, robot e dispositivi, forse libri e film.

## Punti aperti
- Nome dell'app.
- Il report di borsa oggi come si guarda? (serve per Analisi Mercato)
- Spegnere desktop remoto e desktop grafico, se non servono, per liberare RAM.

## Hardware
| Cosa | Stato |
|---|---|
| Raspberry Pi 2 | in uso |
| Robot aspirapolvere | da definire |
| Sensore temperatura/umidità | da comprare |
| Presa smart | da comprare |

## Registro
- **2026-12-13**: Brainstorming, verifica del Raspberry (Fase 0 chiusa), roadmap semplificata.
- **2026-12-24**: Si passa da Dash a Flask, senza login. Create la home e la sottoapp Raspberry.
- **2026-12-24**: Il Raspberry non si collega a Git: i rilasci si fanno con uno zip.
- **2026-12-24**: L'app gira sul Raspberry. Nuovo aspetto con box e sfondi, statistiche complete nella sottoapp Raspberry.
- **2026-12-24**: Vista telefono (predefinita) e vista PC, con un pulsante per passare dall'una all'altra.
- **2026-12-24**: Pronti avvio automatico e aggiornamento con un comando.
- **2026-12-24**: v6 installata sul Raspberry, servizio attivo. Lo zip si scarica subito con `rclone copy -P "drive:Raspberry/NOME.zip" ~`.
- **2026-12-24**: Decisi il metodo di lavoro e la prossima pagina, Lavoro Futuro.
