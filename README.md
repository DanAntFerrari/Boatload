# Boatload

[Italiano](#italiano) · [English](#english) · [Licenza / License](LICENSE)

## Italiano

Boatload è uno strumento locale per macOS. Aiuta chi lavora con più assistenti AI a ritrovare i download di un progetto e a capire quale bozza aprire in Finder.

Immagina di ricevere due bozze dello stesso report e una variante per un altro pubblico. La data di modifica può cambiare anche per una semplice correzione. Con Boatload, chi consegna il report indica quale bozza sostituisce. La variante resta indipendente e i nomi dei file restano invariati.

### Dal download alla revisione

1. **Scegli il progetto.** `dir` restituisce un percorso sotto `~/Downloads/boatload/`. Usa `inbox` per i materiali in arrivo, `cache` per copie recuperabili e `review` per le bozze da valutare. Indica quel percorso al browser o all’assistente.
2. **Se puoi scegliere solo il nome**, usa `prenota` prima del download e salva con il nome univoco restituito. A trasferimento concluso, `controlla` può spostare i file prenotati nella destinazione prevista. Evita di provarlo sui download reali.
3. **Segnala la consegna.** `consegna` applica il tag viola **Ultima versione**. Aggiungi `--revisione` per il giallo **In revisione**. I due tag possono coesistere. Una versione recente può ancora richiedere un riscontro.
4. **Indica il predecessore solo se certo.** Con `--precedente` la vecchia bozza perde solo il tag viola. Gli altri tag restano, compreso il giallo. In caso di dubbio ometti l’opzione. Potresti vedere più file viola finché non chiarisci quale è stato sostituito.

Ogni assistente deve eseguire i comandi esplicitamente. Clonare il repository lascia invariate le impostazioni del browser e degli assistenti.

## English

Boatload is a local macOS tool for people working with multiple AI assistants. It keeps downloads together by project and shows which draft to open in Finder.

Imagine receiving two drafts of a report and a separate version for a different audience. A minor edit can make any of them appear newest. With Boatload, whoever delivers the report identifies the draft it replaces. The alternative stays independent and filenames stay intact.

### From download to review

1. **Choose a project.** `dir` returns a path under `~/Downloads/boatload/`. Use `inbox` for incoming material, `cache` for recoverable copies and `review` for drafts awaiting feedback. Give that path to the browser or assistant.
2. **If you can only choose a filename**, run `prenota` before downloading and use the unique name it returns. Once the transfer finishes, `controlla` can move reserved downloads to their intended destination. Avoid testing it on real downloads.
3. **Mark a delivery.** `consegna` adds the purple **Ultima versione** (latest version) tag. Add `--revisione` for yellow **In revisione** (under review). Both can apply at once because the latest version may still need feedback.
4. **Identify the previous draft only when certain.** With `--precedente`, the older draft loses only the purple tag. Other tags stay in place, including yellow. If unsure, omit the option. Multiple files may remain purple until you clarify which one was replaced.

Each assistant must explicitly run the commands. Cloning the repository leaves browser and assistant settings unchanged.

## Prova isolata / Isolated demo

macOS · Python 3.9+ · Apple Command Line Tools · Volume con attributi estesi / Volume supporting extended attributes

Dalla radice del repository, esegui i test e crea due bozze fittizie in una cartella temporanea. La demo usa una cartella Download isolata.

From the repository root, run the tests and create two sample drafts in a temporary directory. The demo uses an isolated Downloads folder.

```sh
python3 -m unittest discover -s tests -v
swiftc -typecheck src/Menu.swift
(
  set -e
  demo=$(mktemp -d)
  cp src/boatload src/finder-versione "$demo/"
  cd "$demo"
  export HOME="$demo"
  mkdir Downloads
  ./boatload dir Demo --area inbox
  touch draft-1.md draft-2.md
  ./boatload consegna draft-1.md --revisione
  ./boatload consegna draft-2.md --precedente draft-1.md
  open .
)
```

**Risultato atteso / Expected result** — `draft-1.md` 🟡 In revisione · `draft-2.md` 🟣 Ultima versione

## Uso locale / Local use

Copia i due eseguibili insieme in una cartella privata fuori da Git. I registri accanto ai programmi possono contenere nomi e percorsi. In caso di interruzione controlla i tag di entrambi i file. Le due scritture sono separate.

Copy both executables together into a private directory outside Git. Logs beside the programs can contain filenames and paths. If interrupted, check both files because tag updates are separate writes.

[Architettura e privacy / Architecture and privacy](docs/ARCHITECTURE.md) · [Storico / Changelog](CHANGELOG.md)

## Licenza MIT / MIT License

Puoi usare, modificare e distribuire Boatload anche per scopi commerciali. Includi l’avviso di copyright e il testo della [licenza MIT](LICENSE) in tutte le copie o parti sostanziali del software. Il software è fornito senza garanzie.

You may use, modify and distribute Boatload, including for commercial purposes. Include the copyright notice and the [MIT license](LICENSE) in all copies or substantial portions of the software. The software is provided without warranty.
