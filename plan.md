# Piano — Home App

> La memoria del progetto. Si legge prima del codice e si aggiorna a fine sessione.

## Obiettivo
Un'app Flask sul Raspberry di casa che raccoglie in un solo posto le cose di casa.
Si usa da telefono e tablet, anche da fuori con WireGuard. Cresce un pezzo alla volta.

## Regole
- Una cosa alla volta, e sempre la soluzione **più semplice** che funziona.
- Ogni sottoapp è una cartella a sé: se si rompe o si toglie, il resto funziona.
- Il Raspberry è tutto per l'app, ma è piccolo: niente di pesante.
- Pensata per il telefono, in italiano.
- La usiamo in due: niente login nell'app, si entra dal Wi-Fi di casa o con WireGuard.
- I dati restano sul Raspberry, mai su GitHub.

## Prossimo passo
**Passo 4**: scegliere i contenuti della prima sottoapp in arrivo. Il passo 3 si fa quando una sottoapp avrà dati da salvare.

## Roadmap

**App base**
1. **Home e prima sottoapp** ✅: `app.py` e `raspberry/` (temperatura, memoria, disco).
2. **Sul Raspberry** ✅: servizio sempre acceso (`installa.sh`), aggiornamento da zip (`aggiorna.sh`, ancora da usare la prima volta sul Pi).
3. **Dati**: come una sottoapp salva i suoi dati, e il backup fuori dalla SD.
4. **Sottoapp in arrivo**: cose della casa, Lavoro Futuro, Analisi Mercato.
5. **Aspetto** ✅: tema scuro con sfondi, pensato per il telefono.

**App di economia**

6. **Trasloco**: codice di `~/Documents/CodiciBanca` nel repository, dati nella nuova cartella.
7. **Report nell'app**: il report di borsa come pagina dell'app.
8. **Spegnere il vecchio**: via le righe da crontab, si migliora quello che serve.

**Poi**: cose nuove, scelte insieme.

## Idee per dopo
Finanze personali, calendario, meteo e sensori, consumi, robot e dispositivi, forse libri e film.

## Punti aperti
- Nome dell'app.
- Il report di borsa oggi come si guarda? (serve al passo 6)
- Spegnere desktop remoto e desktop grafico, se non servono, per liberare RAM.
- `python3 -m http.server 8050` in `/tmp/prova`: sembra una prova, da spegnere.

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
