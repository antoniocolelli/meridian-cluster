# Meridian

[English](README.md) · Italiano

Un tema per il quadro strumenti della BMW X5 (G05) con iDrive 7. La mappa del telefono prende la maggior parte dello schermo. Velocità e giri stanno su due pannelli di vetro negli angoli in basso, con autonomia e consumo sotto la velocità, e temperatura di olio e acqua sotto i giri. Temperatura esterna e chilometraggio stanno sulla riga in fondo. Il brano, la prossima svolta e le chiamate compaiono e scompaiono intorno.

![Diciassette secondi con Meridian: una linea di luce sale, si divide e diventa i bordi dei pannelli, arrivano i numeri e la mappa, un breve tratto, e la luce si richiude](docs/welcome.webp)

Ti accoglie quando sei salito e hai chiuso la porta, e ti saluta quando spegni l'auto. Poi mostra il viaggio in numeri: quanto lontano, quanto a lungo e, quando si può sapere, il consumo.

Alcune cose compaiono solo quando contano: uno pneumatico che perde aria, una porta aperta, il volume mentre lo giri, le corsie prima di una svolta, il prossimo limite di velocità, i minuti fino a quando il motore è caldo.

![Meridian con un percorso](docs/meridian.jpg)

Finora gira in una sola auto, una X5 xDrive40i. Le immagini vengono dal banco di prova, con una mappa inventata e brani inventati.

![Sei stati: con un percorso, senza, prima che il telefono si colleghi, motore freddo, oltre il limite con il cruise control, in chiamata](docs/states.jpg)

## In auto

Ti serve il [MGU Store](https://github.com/robertnisipeanu/mgu-store) sull'unità principale, e l'auto deve essere online. Non ti serve un account GitHub.

1. **Ferma il tema che hai ora.** Apri la sua app, fermalo e spegni l'avvio con l'auto. Meridian resta fuori dallo schermo finché un altro tema è sopra.
2. **Nelle impostazioni dell'auto, imposta Quadro strumenti > Area display centrale su Vista mappa.**
3. **Aggiungi questo repository allo Store**: Sorgenti > Aggiungi sorgente (sotto Impostazioni nelle versioni più vecchie), scrivi `Drake1804/meridian-cluster`, scegli **Releases**.
4. **Installa Meridian.** Lo Store porta Maps on cluster e il renderer del cluster se mancano.
5. **Riavvia l'unità principale una volta, anche se nessuno lo chiede**: Impostazioni > Riavvia unità principale nello Store. Collega il telefono dopo. Solo allora CarPlay offre la mappa nella misura del tema. Prima è piccola.
6. **Apri Meridian una volta.** La sua pagina dice cosa funziona e cosa manca.

Per toglierlo: **Ferma tema** sulla sua pagina ti ridà subito gli strumenti BMW, e lo Store rimuove l'app.

Il ramo `main` funziona anche come sorgente. L'auto allora costruisce l'app da sola, ci vogliono alcuni minuti, e ogni modifica all'app conta come aggiornamento, anche senza una versione nuova. Provalo se lo Store rifiuta la release perché l'app chiede qualcosa che l'unità principale non ha: una build in auto può lasciarlo fuori.

## Cosa dice la sua pagina

| Riga | Va bene | Se no |
|---|---|---|
| Tema | sul cluster | Dice perché sono visibili gli strumenti BMW, o quale altro tema fermare |
| Renderer del cluster | collegato | Installa o aggiorna Maps on cluster nello Store |
| Mappa del telefono | sul cluster, a grandezza piena | Imposta Vista mappa (passo 2), collega il telefono, o avvia un percorso una volta. Se la mappa c'è ma è piccola, la riga dice cosa fare. Il più delle volte è il riavvio del passo 5 |
| Velocità, giri | entrambi hanno numeri | Senza velocità il tema resta spento |
| Dall'auto | 17 di 17 tipi di valori | La riga dopo nomina quelli che mancano |
| Non ancora visti | non manca nulla | I loro posti sul cluster restano vuoti |
| Brano, svolta, chiamata | cosa c'è in questo momento | |

**Impostazioni > Log QR** mostra il log dell'app come codici. Le foto bastano per capire cosa è andato storto: `kit/tools/qrlog_decode.py` li ritrasforma in testo (serve `pip install zxing-cpp pillow`). Nomi di strade, destinazioni, chiamanti e titoli dei brani non sono nel log.

## Impostazioni

| Impostazione | Scelte, la prima è quella predefinita |
|---|---|
| Lingua | English, Italiano |
| Avvia con l'auto | acceso, spento |
| Mostra il tema in | ogni modalità di guida, solo Sport, ogni modalità tranne Sport |
| Velocità in | mph, km/h |
| Distanza in | miglia, chilometri |
| Temperatura in | Fahrenheit, Celsius |
| Consumo in | mpg, l/100 km, km/l |
| Velocità mostrata | come la mostra BMW, velocità reale |
| Orologio | 12 ore, 24 ore |
| Mappa del telefono | acceso, spento |
| Scheda della svolta | acceso, spento |
| Limite di giri con l'olio freddo | acceso, spento |
| Spazio per i messaggi BMW | acceso, spento |
| Serbatoio | 83 litri, o qualsiasi misura da 35 a 90 |

La lingua cambia la pagina, le impostazioni e le parole che il cluster può disegnare. Parte da English. Un'altra lingua è un catalogo in `kit/runtime/locales`, una scelta nell'impostazione Lingua, e le figure del cluster rifatte da quel catalogo. La strada fino a una svolta è nell'unità scelta per le distanze, qualunque cosa conti il telefono. Un limite di velocità resta il numero sul cartello. In inglese la data è Sun, Dec 27, oppure Sun 27 Dec quando tutte e quattro le unità sono metriche. km/l conta come metrica. In italiano è sempre Dom 27 Dic.

## Un'altra auto

Meridian è fatto per una sola auto, una X5 xDrive40i con motore a benzina. Nessuno l'ha ancora visto in un'altra. Se lo provi nella tua:

- **Imposta la misura del serbatoio** nelle impostazioni, in litri (un gallone USA è 3,8 litri). L'auto manda solo quanti litri restano. La riga sotto l'autonomia conta da questa misura, e l'autonomia diventa ambra sotto il 13% di essa.
- **La parte rossa del contagiri parte da 6.500**, e i colori della temperatura di olio e acqua vanno bene per questo motore. Niente di questo è un'impostazione, e per un diesel la parte rossa parte troppo tardi. I numeri sono `FREE`, `OIL` e `WATER` in [model.js](apps/meridian_cluster/model.js).
- **Provalo prima da fermo**, e controlla che le spie BMW restino visibili.

Qualcosa non va, o funziona nella tua auto? Apri una [issue](https://github.com/Drake1804/meridian-cluster/issues) con modello, anno e cosa dice la pagina di Meridian. Prima di aggiungere una foto, cerca nomi di strade e altre cose private.

## Su un computer

Il banco costruisce l'app come fa lo Store, la fa girare contro un'auto finta e disegna ciò che manda al cluster. Servono Node 18 o più recente e Python 3, nient'altro.

```bash
node bench/server.js
```

Poi apri http://localhost:8078. I pulsanti scelgono percorsi, eventi, modalità e impostazioni. Rotella su, Rotella giù e Pressione rotella sono la rotella destra del volante.

```bash
node bench/test.js
```

Esegue ogni controllo: tutte le impostazioni, la pagina dell'app, un telefono che arriva e se ne va, la sua mappa in ogni misura, chiamate, pneumatici, porte, segnali persi, crash, un altro tema. Ci vogliono circa 25 minuti. Una parola dopo sceglie i controlli il cui nome contiene quella parola. L'inizio del file dice come dividerli su più copie.

```bash
node bench/drive.js 20
```

Guida per 20 minuti e stampa memoria, carico del processore e traffico.

Con `REAL_SERVICE=<programma>` davanti, il banco manda tutto anche al vero servizio di disegno dell'auto. Il programma riceve il percorso di un socket e deve avviare [cluster-render](https://github.com/robertnisipeanu/idrive-apps) su di esso.

L'auto usa Node 8.16.2. `APP_NODE=<percorso di quel node>` davanti fa girare l'app stessa su di esso. Altri due controlli trovano codice troppo nuovo per lui:

```bash
node tools/check-es2017.js
```

```bash
node tools/check-node8.js
```

Un'auto rifiuta tutta l'app quando l'app chiede un solo nome che l'auto non ha. Per questo un controllo la installa su un'unità principale finta, con l'installer dello Store, che prende da GitHub. Quella unità ha i nomi in [car-services.json](tools/car-services.json), tutti visti in auto. Lo stesso controllo chiede al codice di Maps on cluster se trova la misura della nostra mappa nell'app installata:

```bash
node tools/test-install.js
```

Con il percorso di un pacchetto dopo, installa quel pacchetto.

GitHub esegue tutto questo a ogni push, con l'app su Node 8.16.2.

## Fare una release

Lo Store legge la release chiamata [catalog](https://github.com/Drake1804/meridian-cluster/releases/tag/catalog). Contiene il pacchetto dell'app, la sua icona e `catalog.json`, che nomina la versione più recente.

1. Alza `version` in [app.json](apps/meridian_cluster/app.json). Lo Store offre un aggiornamento solo quando sale.
2. Cambia [docs/RELEASE.md](docs/RELEASE.md) se non va più bene. È il testo della pagina della release. La versione italiana è in [docs/RELEASE.it.md](docs/RELEASE.it.md).
3. Fai push su `main`.
4. Su GitHub apri **Actions > Release** e premi **Run workflow**. Questo fa lo stesso:

```bash
gh workflow run Release -R Drake1804/meridian-cluster
```

Esegue prima ogni controllo e carica solo se passano tutti. Lo Store in auto mostra allora l'aggiornamento.

Una versione pubblicata non cambia mai, perché un'auto può già averla. Se l'app è diversa da ciò che è pubblicato sotto il suo numero, l'esecuzione si ferma e chiede un numero più alto. Per vedere cosa farebbe un'esecuzione, senza caricare nulla:

```bash
node tools/publish.js --dry-run
```

## Cosa c'è dove

| Percorso | Cosa |
|---|---|
| `apps/meridian_cluster/main.js` | l'app: avvia e ferma il tema, la sua pagina sul display centrale |
| `feed.js`, `media.js`, `messages.js`, `turns.js`, `nav.js` | ascoltano l'auto: strumenti, brano e chiamate, messaggi BMW, svolte |
| `phonemap.js` | se la mappa del telefono è sul cluster, e quanto è grande la sua immagine |
| `start.js` | quanto è durato un avvio, e cosa ha aspettato |
| `model.js` | decide cosa mostrare, in valori semplici |
| `theme.js`, `shaders.js`, `letters.js`, `motion.js` | lo disegnano sul cluster |
| `light.js` | la luce che accoglie e saluta. Il cluster riceve tutto il movimento prima che inizi e lo esegue da solo |
| `backdrop.js` | la copertina sfocata dietro la musica |
| `art/` | caratteri e icone, fatti da `bench/bake.js` |
| `app.json` | i segnali che ascolta, le sue impostazioni |
| `icon.png` | il riquadro dell'app nel menu App, 140 × 140. Fatto da `bench/icon.svg` con `bench/bake.js` |
| `bench/` | il banco di prova. Nulla di esso va in auto. `film.js` e `clip.py` fanno l'immagine in movimento sopra |
| `prototype/` | il disegno come pagina per il browser. L'auto finta del banco guida con la sua simulazione |
| `kit/` | l'MGU App Kit con cui è costruita l'app. Le mie modifiche sono segnate "Meridian" |
| `tools/` | fa e carica una release, la installa su un'unità principale finta, e controlla il codice per la versione Node dell'auto |
| `mgu-repo.json` | dice allo Store come costruire l'app dal ramo |

## Regole che il codice tiene

- Legge l'auto. La rotella destra apre la scheda del brano, e precedente, pausa o successiva va al lettore del telefono. Nulla va alle centraline dell'auto.
- Gli avvisi BMW vengono prima: la riga in basso si apre per loro.
- Un avviso su uno pneumatico o una porta mostra solo ciò che l'auto stessa manda. L'avviso BMW viene prima e conta ancora.
- Un valore che non arriva lascia il suo posto vuoto. Nulla è indovinato, con un'eccezione: un'auto spenta che non manda velocità mostra 0.
- La mappa del telefono non viene mai stirata. Un'immagine piccola ha una finestra piccola.
- Da spento, Meridian arriva sul cluster solo quando qualcuno è appena salito e le porte sono chiuse, una volta, e mai mentre il cluster è scuro. Se ne va quando l'auto dice che non c'è nessuno, quando il cluster si spegne, o dopo mezz'ora.
- L'accoglienza e il saluto non trattengono nulla: metti la marcia, o BMW ha qualcosa di nuovo da dire, e la luce è finita.
- Mentre una porta è aperta, il cluster riprende lo schermo per circa otto secondi e mostra gli strumenti BMW. Nessuna app può disegnare lì allora, quindi le luci di Meridian partono prima che una porta si apra o dopo che è chiusa.
- Niente velocità, niente renderer, troppi errori o un altro tema sullo schermo: Meridian se ne va, e gli strumenti BMW tornano.
- Nulla esce dall'auto.

## Licenze

Il codice di Meridian è sotto GPL-3.0-or-later ([LICENSE](LICENSE)).

Il client di disegno, il lettore delle svolte, il kit e i decoder delle immagini sono di altri e tengono le loro licenze. [NOTICE](apps/meridian_cluster/NOTICE) li nomina. I caratteri sono Saira ed Exo 2 (SIL Open Font License).

BMW non ha nulla a che fare con questa app.
