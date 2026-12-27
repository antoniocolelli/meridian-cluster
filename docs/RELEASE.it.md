[English](RELEASE.md) · Italiano

Un tema per il quadro strumenti della BMW X5 (G05) con iDrive 7. La mappa del telefono prende la maggior parte dello schermo, velocità e giri stanno su due pannelli di vetro, con autonomia e consumo sotto la velocità, e temperatura di olio e acqua sotto i giri. Temperatura esterna e chilometraggio stanno sulla riga in fondo. Il brano, la prossima svolta e le chiamate compaiono e scompaiono intorno.

![Meridian con un percorso](https://raw.githubusercontent.com/Drake1804/meridian-cluster/main/docs/meridian.jpg)

Finora gira in una sola auto, una X5 xDrive40i. Ogni versione passa anche da un banco di prova, sulla versione di Node che ha l'auto.

**Novità in 0.1.16**

- **La rotella destra.** Scorri, e Meridian mostra il brano in riproduzione, con Precedente, Pausa e Successiva. Quella che la pressione prende sta tra parentesi. Premi la rotella per prenderla. Mentre il brano è in pausa, Pausa diventa Riprendi. La scheda se ne va dopo qualche secondo di quiete.
- **Consumo in km/l**, accanto a mpg e l/100 km.

**Novità in 0.1.15**

- **Corretto: Meridian poteva restare via finché l'auto non si muoveva.** Un'auto ferma dice la velocità solo quando cambia. Se la prima lettura falliva all'avvio, gli strumenti BMW restavano finché non partivi. Ora Meridian chiede di nuovo finché non ha una velocità.
- **Cosa ha aspettato un avvio.** La pagina di Meridian sul display centrale ha una riga nuova, "Ultimo avvio": quanto è passato dall'accensione dell'auto fino a quando Meridian era sul cluster, e a cosa è andato il tempo.

**Novità in 0.1.14**

- **Corretto: l'accoglienza e il saluto non si vedevano in auto.** Mentre una porta è aperta, il cluster riprende lo schermo per circa otto secondi e mostra gli strumenti BMW. Nessuna app può disegnare lì allora, e le due luci partivano proprio in quei secondi. Ora l'accoglienza aspetta che le porte siano chiuse. Se qualcun altro sale durante, riparte.
- **Il saluto arriva quando spegni l'auto**, prima di aprire la porta. Dopo vedi il viaggio in numeri, e Meridian resta finché non scendi, come prima.
- **L'accoglienza continua quando avvii il motore**, finché l'auto resta in P. Finisce subito quando metti la marcia o BMW ha qualcosa di nuovo da dire.

**Novità in 0.1.13**

- **Uno pneumatico che perde aria.** Una scheda mostra l'auto dall'alto con tutte e quattro le pressioni, quanto manca e quanto dovrebbe essere. Dopo sette secondi una piccola auto con la pressione resta sulla riga in basso. Diventa ambra da 0,2 bar (3 psi) in meno, e rossa quando manca un quinto.
- **Una porta, il portellone o il cofano aperti.** Da fermo, una piccola auto sulla riga in basso mostra quale. Se guidi così, una scheda lo dice per sei secondi, e la piccola auto pulsa finché non è chiuso.
- **Il volume**, mentre lo giri: un altoparlante e un numero sotto il brano, e la riga del brano mostra quanto è alto.
- **Corsie, e la svolta dopo la prossima.** Vicino a una svolta, una striscia sotto la scheda mostra le corsie, quelle giuste in bianco. Se subito dopo c'è un'altra svolta, una piccola freccia lo dice. Entrambe arrivano dal telefono, dove le sue mappe le hanno.
- **Il prossimo limite di velocità**, piccolo sotto quello che vale ora, se l'auto lo manda.
- **Minuti fino a quando il motore è caldo**, accanto al fiocco di neve nel contagiri. Il numero arriva dopo circa due minuti di guida, quando Meridian ha visto quanto in fretta si scalda l'olio.
- **Il viaggio in numeri.** Spegni l'auto, e per dieci secondi vedi quanto lontano sei andato e quanto è durato. C'è anche il consumo quando si può sapere per questo viaggio da solo, il che di solito vuol dire che il computer di bordo BMW è stato azzerato al suo inizio.

**Novità in 0.1.12**

- **Un'accoglienza e un saluto.** Quando sali, una linea di luce sale nel buio e si divide, e le due metà diventano i bordi dei pannelli. Poi i giri fanno una passata, arrivano i numeri, e per ultima la mappa. Ci vogliono circa quattro secondi. Se avvii il motore prima, finisce subito. Quando lasci l'auto, i bordi si chiudono sulla mappa e scendono in un'ultima scintilla.
- **Meridian arriva quando sali.** Finora gli strumenti BMW restavano finché l'accensione non era inserita. Ora Meridian prende il posto circa due secondi dopo che sei salito, con OFF nel contagiri, e resta durante l'avvio. Quando l'auto conta come occupata dipende da BMW. Se hai scelto certe modalità di guida per Meridian, arriva solo in quelle.

**Novità in 0.1.11**

- **Corretto: le copertine vanno al loro brano.** Dopo una stazione o un brano senza copertina, il successivo poteva restare senza la sua. Un salto rapido poteva tenere la copertina del brano precedente, e una stazione poteva mostrare quella del telefono.

**Novità in 0.1.10**

- **Il chilometraggio dell'auto**, accanto alla temperatura esterna, nell'unità scelta per le distanze. L'auto manda chilometri interi, quindi in miglia può differire di uno dal numero BMW.
- **Meno parole.** "Range", "Average" e "Outside" non ci sono più: lo dicono le icone e le unità.

**Novità in 0.1.9**

- **Meridian resta quando spegni l'auto.** Finora gli strumenti BMW tornavano subito. Ora la mappa, la musica e tutti i numeri restano, con OFF nel contagiri, finché non hai lasciato l'auto o il cluster si spegne. Quando l'auto conta come lasciata dipende da BMW: quando la chiudi, dopo alcuni minuti, o appena si apre una porta anteriore, se "Spegni il veicolo dopo l'apertura della porta" è attivo nelle impostazioni dell'auto.

**Novità in 0.1.8**

- **La copertina del brano riempie lo sfondo** mentre non c'è la mappa: sfocata, attenuata, e che svanisce come la mappa. Da un brano all'altro le copertine si fondono. Un brano o una stazione senza copertina tiene lo sfondo nero, e così fa una chiamata.
- **Corretto:** dopo molti brani la copertina poteva essere quella di un brano precedente, o mancare.

**Novità in 0.1.7**

- **La misura del serbatoio è un'impostazione.** Parte da 83 litri, il serbatoio della X5 xDrive40i. In un'auto con un altro serbatoio, la riga sotto l'autonomia finora era sbagliata.
- **Corretto:** subito dopo l'avvio, la pagina dell'app poteva dire per un momento che Maps on cluster non è in esecuzione.
- **Meridian ha una licenza ora:** GPL-3.0-or-later.

**Novità in 0.1.6**

- **Una nuova icona dell'app.** È lo stesso segno, più grande e con i bordi lisci.

**Novità in 0.1.5**

- **La mappa sfuma su ogni lato.** In alto segue la curva della cornice del cluster, che prima la tagliava di netto in entrambi gli angoli. I lati e il fondo si spengono più dolcemente, così non si vede un bordo della mappa.

**Novità in 0.1.4**

- **Il consumo accanto all'autonomia.** È la media del computer di bordo dell'auto, in mpg o l/100 km.
- **La velocità impostata del cruise control è salita**, a destra della velocità. Prima stava dove ora c'è il consumo.

**Novità in 0.1.3**

- **La mappa del telefono non viene più stirata.** Il tema chiede al telefono una mappa nella sua misura, e CarPlay la offre solo dopo un riavvio dell'unità principale (passo 5). Fino ad allora la mappa piccola è mostrata grande quanto è, e la pagina dell'app dice cosa fare.
- **Unità una per una.** Velocità, distanza, temperatura e consumo hanno ciascuno un'impostazione propria. La strada fino a una svolta segue quella della distanza.
- **Corretto:** la mappa poteva sparire mentre l'auto era ferma.

## Installazione

L'auto deve essere online. Non ti serve un account GitHub.

1. **Ferma qualsiasi altro tema del cluster**, nella sua app, e spegni il suo avvio con l'auto. Meridian resta fuori dallo schermo finché un altro tema è sopra.
2. Nelle impostazioni dell'auto, imposta **Quadro strumenti > Area display centrale** su **Vista mappa**.
3. Nello Store apri **Sorgenti > Aggiungi sorgente**, scrivi `Drake1804/meridian-cluster` e scegli **Releases**.
4. Installa **Meridian**. Lo Store porta Maps on cluster e il renderer del cluster se mancano.
5. **Riavvia l'unità principale una volta, anche se nessuno lo chiede**: **Impostazioni > Riavvia unità principale** nello Store. Collega il telefono dopo. Solo allora CarPlay offre la mappa nella misura del tema.
6. Apri Meridian una volta. La sua pagina dice cosa funziona e cosa manca.

**Ferma tema** su quella pagina ti ridà subito gli strumenti BMW, e lo Store rimuove l'app.

Il [README](https://github.com/Drake1804/meridian-cluster/blob/main/README.it.md) spiega la pagina, le impostazioni e cosa fare quando qualcosa non va. Per un'auto diversa dalla X5 xDrive40i, leggi prima [Un'altra auto](https://github.com/Drake1804/meridian-cluster/blob/main/README.it.md#unaltra-auto). I problemi vanno alle [Issues](https://github.com/Drake1804/meridian-cluster/issues).

## Sorgente

Questo repository è il sorgente, sotto GPL-3.0-or-later. Il pacchetto non contiene codice BMW: l'unità principale aggiunge da sola la parte BMW. Le parti fatte da altri sono nominate nel [NOTICE](https://github.com/Drake1804/meridian-cluster/blob/main/apps/meridian_cluster/NOTICE).
