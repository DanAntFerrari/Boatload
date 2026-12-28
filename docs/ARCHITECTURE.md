# Componenti e confini

Per ridistribuire Boatload, includi il file [LICENSE](../LICENSE) con il copyright e la licenza MIT.

- src/boatload gestisce cartelle, prenotazioni, ricevute, controlli e consegne. Le aree sono inbox, cache e review. Il comando controlla può spostare download prenotati. Evitarlo come prova su dati reali.
- src/finder-versione legge e verifica gli attributi estesi di Finder. Le consegne sono serializzate. Le scritture sui due file sono separate. In caso di interruzione verificare entrambi i tag.
- src/Menu.swift e src/dashboard.py forniscono la vista di stato. Presuppongono una distribuzione locale in ~/.local/share/boatload e servizi configurati separatamente. La voce Spazio è opzionale. Il repository non installa agenti di avvio.
- Neat Download Manager è opzionale. L'integrazione legge il suo database locale e dipende dallo schema. Per le ricevute con nome invariato impostare BOATLOAD_RECEIPT_HOST al solo hostname HTTPS autorizzato in minuscolo. Senza configurazione la verifica rifiuta la ricevuta. BOATLOAD_JOB_PREFIX identifica il prefisso locale dei servizi, con valore iniziale local. incluso il punto.

## Prima della pubblicazione

Controllare i file nell’indice Git e la cronologia, l’identità pubblica dei commit e i diritti di distribuzione. Non includere domini privati, nomi cliente, configurazioni personali, ricevute, ticket, URL di download, log o screenshot reali. I registri locali possono contenere nomi e percorsi di documenti. Le segnalazioni pubbliche devono utilizzare esempi sintetici.

## Come mantenere la versione

Modificare i sorgenti qui, aggiungere una prova ripetibile, aggiornare il changelog e verificare la differenza rispetto all’installazione prima di distribuirla. Mantenere separati i parametri privati. Non copiare la directory operativa nel repository.

## Components and privacy

When redistributing Boatload, include the [LICENSE](../LICENSE) file with the copyright notice and MIT license.

- `src/boatload` handles folders, reservations, receipts and deliveries. The `controlla` command can move reserved downloads.
- `src/finder-versione` reads and verifies Finder extended attributes. Deliveries run serially. Check both files after an interruption because writes are separate.
- `src/Menu.swift` and `src/dashboard.py` display status. They expect a local deployment under `~/.local/share/boatload` and separately configured services. The repository installs no launch agents. The Space entry is optional.
- Optional Neat Download Manager support depends on its local database schema. For unchanged filenames, set `BOATLOAD_RECEIPT_HOST` to the authorized lowercase HTTPS hostname only. Without it, receipt validation fails. The service prefix `BOATLOAD_JOB_PREFIX` defaults to `local.` including the dot.

Keep logs, receipts, download URLs, private settings and real screenshots out of Git. Use synthetic data in issues. Check the staged changes, history and public author identity before publishing. Update tests and the changelog with changes. Deployment is separate.
