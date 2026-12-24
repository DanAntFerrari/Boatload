# Componenti e confini

- src/boatload gestisce cartelle, prenotazioni, ricevute, controlli e consegne. Le aree sono inbox, cache e review. Il comando controlla può spostare download prenotati. Evitarlo come prova su dati reali.
- src/finder-versione legge e verifica gli attributi estesi di Finder. Le consegne sono serializzate. Le scritture sui due file sono separate. In caso di interruzione verificare entrambi i tag.
- src/Menu.swift e src/dashboard.py forniscono la vista di stato. Presuppongono una distribuzione locale in ~/.local/share/boatload e servizi configurati separatamente. La voce Spazio è opzionale. Il repository non installa agenti di avvio.
- Neat Download Manager è opzionale. L'integrazione legge il suo database locale e dipende dallo schema. Per le ricevute con nome invariato impostare BOATLOAD_RECEIPT_HOST al solo hostname HTTPS autorizzato in minuscolo. Senza configurazione la verifica rifiuta la ricevuta. BOATLOAD_JOB_PREFIX identifica il prefisso locale dei servizi, con valore iniziale local. incluso il punto.

## Prima della pubblicazione

Controllare i file nell’indice Git e la cronologia, l’identità pubblica dei commit e i diritti di distribuzione. Non includere domini privati, nomi cliente, configurazioni personali, ricevute, ticket, URL di download, log o screenshot reali. I registri locali possono contenere nomi e percorsi di documenti. Le segnalazioni pubbliche devono utilizzare esempi sintetici.

## Come mantenere la versione

Modificare i sorgenti qui, aggiungere una prova ripetibile, aggiornare il changelog e verificare la differenza rispetto all’installazione prima di distribuirla. Mantenere separati i parametri privati. Non copiare la directory operativa nel repository.
