# Boatload

Utility locale per macOS che organizza i download degli assistenti per progetto e distingue le versioni consegnate usando i tag del Finder.

**Stato** · Sorgenti di sviluppo. Questa copia è separata dall’installazione attiva. Le modifiche nel repository non si installano automaticamente.

## Prova isolata

Su macOS con Python 3.9 o successivo, strumenti a riga di comando Apple e un volume che supporta gli attributi estesi, eseguire dalla radice del repository

```sh
python3 -m unittest discover -s tests -v
swiftc -typecheck src/Menu.swift
```

I test usano una cartella temporanea e documenti fittizi. Non richiedono Neat o un account cloud.

## Uso

Copiare insieme i due eseguibili boatload e finder-versione in una cartella privata, esterna a Git e distinta da eventuali installazioni esistenti. Il programma registra prenotazioni e movimenti accanto agli eseguibili. Dalla cartella scelta, su file propri di prova

```sh
./boatload dir Demo --area inbox
./boatload consegna "bozza 1.md" --revisione
./boatload consegna "bozza 2.md" --precedente "bozza 1.md"
```

Il primo comando crea una destinazione in ~/Downloads/boatload/Demo/inbox. Per le consegne, i due documenti devono già esistere. Il viola passa alla seconda bozza. Il giallo resta sulla prima. I nomi e i contenuti restano invariati. Ogni assistente deve indicare esplicitamente il predecessore certo. Ometterlo in caso di dubbio.

[Architettura, configurazione e privacy](docs/ARCHITECTURE.md) · [Evoluzione e prossimi passi](CHANGELOG.md)
