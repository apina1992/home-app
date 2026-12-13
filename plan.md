# Piano — Home App

> La memoria del progetto. Si legge prima del codice e si aggiorna a fine sessione.

## Obiettivo
Un'app Dash sul Raspberry di casa che raccoglie in un solo posto le cose di casa.
Si usa da telefono e tablet, anche da fuori con WireGuard. Cresce un pezzo alla volta.

## Regole
- Una cosa alla volta, e sempre la soluzione **più semplice** che funziona.
- Ogni link è un modulo a sé: se si rompe, il resto funziona.
- Il Raspberry è tutto per l'app, ma è piccolo: niente di pesante.
- Mobile, tema scuro, in italiano.
- I dati restano sul Raspberry, mai su GitHub.

## Prossimo passo
**Giorno 1.**

## Roadmap
Un giorno = una sessione = una pull request da provare sul Raspberry.

**App base**
1. **Home e moduli** ⏳: la home con i link e un modulo di prova; un modulo rotto non blocca l'app.
2. **Sul Raspberry**: login, avvio automatico, un comando per aggiornare.
3. **Aspetto**: tema scuro pensato per il telefono.
4. **Modulo "Raspberry"**: temperatura, RAM, disco.
5. **Dati**: come un modulo salva i suoi dati; istruzioni per creare un modulo nuovo.

**App di economia**

6. **Trasloco**: codice di `~/Documents/CodiciBanca` nel repository, dati nella nuova cartella.
7. **Report nell'app**: il report di borsa come pagina dell'app.
8. **Spegnere il vecchio**: via le righe da crontab, si migliora quello che serve.

**Poi**: cose nuove, scelte insieme.

## Idee per dopo
Finanze personali, calendario, meteo e sensori, consumi, robot e dispositivi, forse libri e film.

## Punti aperti
- Nome dell'app.
- Il report di borsa oggi come si guarda? (serve al giorno 6)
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
