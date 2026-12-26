#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Costruisce una pagina per ciascuna materia dei manuali normativi.

Perchè esiste: gli articoli di una stessa materia erano trentatrè pagine
che non si parlavano fra loro. Queste pagine le raccolgono, spiegano che cosa
il concorso chiede di quella materia e portano al manuale. Sono anche le
pagine che possono competere su ricerche di mezzo livello come
«diritto amministrativo per concorsi», dove un singolo articolo non arriva.

Da dove prende le cose:
  articoli.json   l'elenco degli articoli, con il campo «manuali»
  catalogo.json   i manuali, per la scheda in fondo

Cosa scrive:
  materie/<id>.html

Uso:  python3 _tools/genera_materie.py
"""

import html
import json
import pathlib
import sys

RADICE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comune                 # noqa: E402
import genera_articoli as ga  # noqa: E402

SITO = comune.SITO

# Per ogni materia: il titolo della pagina, la riga di apertura, la descrizione
# per i motori e i due paragrafi di introduzione. I testi stanno qui e non nei
# dati perché cambiano di rado e vanno scritti, non compilati.
MATERIE = [
    {
        "id": "amministrativo",
        "nome": "Diritto amministrativo",
        "h1": "Diritto amministrativo, norma per norma",
        "lead": "La materia che compare in quasi ogni concorso, è anche quella su cui "
                "si perdono più punti: non per la difficoltà dei concetti, ma "
                "perché i quesiti si giocano su termini e numeri precisi.",
        "descrizione": "Le norme di diritto amministrativo spiegate una alla volta: "
                       "procedimento, accesso agli atti, silenzio-assenso, autotutela, "
                       "responsabilità. Articoli gratuiti e il manuale a 384 schede.",
        "intro": [
            "Il diritto amministrativo entra in quasi tutti i bandi, e nei quiz "
            "si presenta quasi sempre allo stesso modo: una domanda su un termine, "
            "su chi ha la competenza, o sulla differenza fra due istituti vicini. "
            "Sapere che cos'è l'autotutela non basta; serve sapere entro quanti "
            "mesi si può annullare d'ufficio, e che cosa cambia se il provvedimento "
            "era stato ottenuto con una dichiarazione falsa.",
            "Gli articoli qui sotto prendono una norma alla volta e la spiegano a "
            "chi non è giurista: che cosa dice, perché esiste, un caso concreto e "
            "le trappole che ricorrono nei quesiti. La legge 241/1990 e il testo "
            "unico sul pubblico impiego fanno la parte del leone, perché è da lì "
            "che vengono la maggior parte delle domande.",
        ],
    },
    {
        "id": "lavoro",
        "nome": "Diritto del lavoro",
        "h1": "Diritto del lavoro e pubblico impiego",
        "lead": "Il rapporto di lavoro alle dipendenze della pubblica amministrazione "
                "ha regole sue, e i quesiti vivono quasi sempre sul confine con il "
                "lavoro privato.",
        "descrizione": "Le norme di diritto del lavoro e di pubblico impiego spiegate "
                       "una alla volta: subordinazione, mansioni, concorso, "
                       "responsabilità disciplinare. Articoli gratuiti e il manuale "
                       "a 200 norme.",
        "intro": [
            "Nei concorsi il diritto del lavoro arriva quasi sempre nella sua "
            "versione pubblica: accesso per concorso, mansioni, orario, "
            "responsabilità disciplinare, incompatibilità. Il codice civile "
            "resta però lo sfondo, e le domande più insidiose chiedono proprio "
            "di distinguere: che cosa vale per tutti i lavoratori e che cosa vale "
            "solo per chi lavora in un ufficio pubblico.",
            "Gli articoli raccolti qui partono dalla norma e arrivano al caso: "
            "l'art. 2094 del codice civile per la subordinazione, il d.lgs. "
            "165/2001 per il pubblico impiego, le disposizioni sulle incompatibilità "
            "e sull'obbligo di astensione.",
        ],
    },
    {
        "id": "penale",
        "nome": "Diritto penale",
        "h1": "Diritto penale: i reati che riguardano la pubblica amministrazione",
        "lead": "Nei concorsi il penale si restringe quasi sempre ai delitti dei "
                "pubblici ufficiali, ed è una materia dove la differenza fra due "
                "reati sta in una parola.",
        "descrizione": "I reati contro la pubblica amministrazione spiegati uno alla "
                       "volta: corruzione, concussione, induzione indebita, peculato, "
                       "abuso d'ufficio. Articoli gratuiti e il manuale a 231 norme.",
        "intro": [
            "Un concorso amministrativo non chiede quasi mai il penale per intero. "
            "Chiede i delitti contro la pubblica amministrazione, e li chiede nel "
            "modo più scivoloso: due fattispecie quasi identiche, e una sola "
            "risposta esatta. La distinzione fra concussione e induzione indebita, "
            "o fra peculato e appropriazione, si regge su chi ha ancora una scelta "
            "e su che cosa il funzionario aveva già in mano.",
            "Gli articoli qui sotto trattano una fattispecie per volta, con il testo "
            "dell'articolo, il bene giuridico che protegge e il confine con il reato "
            "vicino. È il modo in cui le commissioni costruiscono le domande.",
        ],
    },
    {
        "id": "unione-europea",
        "nome": "Diritto dell'Unione europea",
        "h1": "Diritto dell'Unione europea per i concorsi",
        "lead": "Poche domande per concorso, ma quasi sempre sulle stesse cose: le "
                "fonti, chi fa che cosa fra le istituzioni, e come una norma europea "
                "entra nell'ordinamento italiano.",
        "descrizione": "Le norme fondamentali del diritto dell'Unione europea spiegate "
                       "una alla volta: fonti, istituzioni, regolamenti e direttive, "
                       "rapporti con il diritto interno. Articoli gratuiti e il manuale "
                       "a 200 norme.",
        "intro": [
            "Il diritto dell'Unione pesa poco in numero di quesiti e molto in "
            "percentuale di errori, perché si studia per ultimo e si ricorda male. "
            "Le domande ricorrenti sono tre: che differenza c'è fra un regolamento "
            "e una direttiva, chi adotta che cosa, e che cosa succede quando una "
            "norma italiana contrasta con una europea.",
            "Gli articoli raccolti qui rispondono a quelle domande partendo dai "
            "trattati, senza passare per la storia dell'integrazione europea, che "
            "nei quiz non viene chiesta.",
        ],
    },
    {
        "id": "previdenza",
        "nome": "Previdenza e legislazione sociale",
        "h1": "Previdenza e legislazione sociale",
        "lead": "La materia dei concorsi INPS, dove le domande sono quasi tutte su "
                "requisiti, importi e termini: numeri, non principi.",
        "descrizione": "Le norme di previdenza e legislazione sociale spiegate una "
                       "alla volta: prestazioni, requisiti, contribuzione, "
                       "ammortizzatori. Articoli gratuiti e il manuale normativo.",
        "intro": [
            "Nei concorsi degli enti previdenziali la legislazione sociale non si "
            "chiede per concetti ma per dati: chi ha diritto a che cosa, a quali "
            "condizioni, entro quale termine. È una materia che si impara male "
            "leggendo e bene schematizzando, perché quello che resta in mente "
            "devono essere i requisiti.",
            "Gli articoli qui raccolti prendono una prestazione o un istituto per "
            "volta e ne tengono insieme la norma e le cifre, che sono la parte "
            "che il quesito chiede.",
        ],
    },
    {
        "id": "tributario",
        "nome": "Diritto tributario",
        "h1": "Diritto tributario per i concorsi",
        "lead": "Statuto del contribuente, accertamento, riscossione: le domande "
                "stanno quasi sempre sui termini e su chi ha l'onere della prova.",
        "descrizione": "Le norme di diritto tributario spiegate una alla volta: "
                       "statuto del contribuente, accertamento, riscossione, "
                       "contenzioso. Articoli gratuiti e il manuale a 246 norme.",
        "intro": [
            "Il diritto tributario nei concorsi non è la materia dei "
            "commercialisti. Sono le regole del procedimento: come si notifica un "
            "atto, entro quando si può accertare, che cosa deve contenere la "
            "motivazione, chi deve provare che cosa. Molte di quelle regole sono "
            "le stesse del procedimento amministrativo, lette in un contesto "
            "diverso.",
            "Gli articoli raccolti qui partono dallo Statuto del contribuente e "
            "arrivano al contenzioso, tenendo sempre il termine accanto alla norma "
            "che lo stabilisce.",
        ],
    },
]


def scheda_articolo(a):
    return f"""        <article class="post">
          <p class="collana">{html.escape(a['occhiello'])} · {ga.data_estesa(a['data'])}</p>
          <h3><a href="/articoli/{a['slug']}.html">{html.escape(a['titolo'])}</a></h3>
          <p>{html.escape(a['sommario'])}</p>
        </article>"""


def manuale(m):
    if not m:
        return ""
    copertina = ""
    if m.get("copertina"):
        copertina = (f'            <a class="book-cover" href="{html.escape(m["link"], quote=True)}"\n'
                     f'               target="_blank" rel="noopener" aria-label="Copertina di {html.escape(m["titolo"])}">\n'
                     f'              <img src="/{html.escape(m["copertina"], quote=True)}" alt="Copertina di {html.escape(m["titolo"])}" loading="lazy">\n'
                     f'            </a>\n')
    misura = (f'<span class="norme mono">{html.escape(m.get("misura", ""))}</span>'
              if m.get("misura") else "")
    return f"""      <div class="catalog">
          <article class="book">
{copertina}            <div class="book-body">
              <span class="tag tag-available">Il manuale della materia</span>
              <p class="collana">{html.escape(m['materia'])}</p>
              <h3>{html.escape(m['titolo'])}</h3>
              <p>{html.escape(m['descrizione'])}</p>
              <div class="book-foot">
                {misura}
                <a href="{html.escape(m['link'], quote=True)}" class="btn btn-ghost"
                   target="_blank" rel="noopener">Acquista su Amazon</a>
              </div>
            </div>
          </article>
      </div>"""


def dati(mat, articoli):
    blocco = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": f"{mat['nome']} — Normaria Edizioni",
        "description": mat["descrizione"],
        "inLanguage": "it",
        "url": f"{SITO}/materie/{mat['id']}.html",
        "isPartOf": {"@type": "WebSite", "name": "Normaria Edizioni", "url": SITO + "/"},
        "mainEntity": {
            "@type": "ItemList",
            "itemListElement": [
                {"@type": "ListItem", "position": i,
                 "url": f"{SITO}/articoli/{a['slug']}.html", "name": a["titolo"]}
                for i, a in enumerate(articoli, start=1)],
        },
    }
    return ('  <script type="application/ld+json">\n'
            + json.dumps(blocco, ensure_ascii=False, indent=2) + "\n  </script>\n")


def pagina(mat, articoli, m):
    intro = "\n".join(f"      <p>{p}</p>" for p in mat["intro"])
    elenco = "\n\n".join(scheda_articolo(a) for a in articoli)
    quanti = len(articoli)
    riga = ("Un articolo, per ora." if quanti == 1
            else f"{quanti} articoli, dal più recente.")

    corpo = f"""  <main id="contenuto">

  <section class="hero hero-stretto hero-doc">
    <div class="wrap">
      <div>
        <p class="eyebrow">Materia</p>
        <h1>{html.escape(mat['h1'])}</h1>
        <p class="lead">{html.escape(mat['lead'])}</p>
      </div>
    </div>
  </section>

  <section class="doc-wide">
    <div class="wrap">
      <p class="briciole"><a href="/articoli.html">Articoli</a> · {html.escape(mat['nome'])}</p>
{intro}

      <h2 class="group-title">Le norme spiegate</h2>
      <p>{riga}</p>
      <div class="posts">
{elenco}
      </div>

      <h2 class="group-title">Tutta la materia in un volume</h2>
      <p>Gli articoli spiegano una norma per volta. Il manuale le tiene tutte,
         ciascuna su una scheda della stessa forma: il testo, perché conta,
         i collegamenti, i termini chiave.</p>
{manuale(m)}

      <p class="rimandi-piu"><a href="/articoli.html">Tutti gli articoli del sito</a></p>
    </div>
  </section>

  </main>"""

    return comune.pagina(
        titolo=f"{mat['nome']} per i concorsi: le norme spiegate | Normaria",
        descrizione=mat["descrizione"],
        canonico=f"{SITO}/materie/{mat['id']}.html",
        attiva="articoli", su="../", corpo=corpo, extra=dati(mat, articoli))


def main():
    articoli = json.loads((RADICE / "articoli.json").read_text(encoding="utf-8"))["articoli"]
    articoli.sort(key=lambda a: a["data"], reverse=True)
    catalogo = json.loads((RADICE / "catalogo.json").read_text(encoding="utf-8"))
    per_id = {m["id"]: m for s in catalogo["sezioni"] for m in s["manuali"]}

    (RADICE / "materie").mkdir(exist_ok=True)
    fatte = 0
    for mat in MATERIE:
        suoi = [a for a in articoli if mat["id"] in a.get("manuali", [])]
        if not suoi:
            continue
        (RADICE / "materie" / f"{mat['id']}.html").write_text(
            pagina(mat, suoi, per_id.get(mat["id"])), encoding="utf-8")
        fatte += 1
    print(f"Fatto: {fatte} pagine di materia")


if __name__ == "__main__":
    main()
