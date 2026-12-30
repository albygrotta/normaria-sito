#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
La pagina dei materiali del libro «È un tuo diritto»: normaria.net/diritto-7284/

È l'indirizzo stampato nel libro (pagina 200) e nell'ebook. ATTENZIONE:
- l'indirizzo /diritto-7284/ non va mai cambiato, i libri stampati lo portano per sempre;
- i due file si scaricano SENZA chiedere l'email: Amazon KDP vieta nei libri i
  link a moduli che chiedono dati ai lettori. Per questo il modulo sta in una
  pagina a parte (/diritto-7284/iscrizione.html) e non qui.
Le due pagine sono fuori dalla sitemap e dai motori di ricerca, e riservate a chi ha il libro:
nessuna pagina del sito (nemmeno privacy o robots.txt) deve citarne l'indirizzo.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import comune  # noqa: E402

RADICE = pathlib.Path(__file__).resolve().parent.parent
CARTELLA = "diritto-7284"
NOINDEX = '  <meta name="robots" content="noindex, nofollow, noarchive">\n'

# modulo Brevo della lista «Bonus - È un tuo diritto (lettori)» (#11). Il token finisce con "==".
MODULO_BONUS = "https://7afa150f.sibforms.com/serve/MUIFALsqmHFcEhdF3RKMMVEACXz7zOQ987mtfwhjRtzEpUu0wUo83_QVOeY5E4ePYgHYuDqkoo-680BbC_uiJLvFAKnAFCT2zwSnja-pTIg1g0XGTYOxyaXAfOom6_Hooe4B3Lgd4QE3BmfAii7biL5ykVsfZeQBP1aA3nzML_e6hQZwr8jG1pwiYM_2ZU6Q-ZA2tiegwYs7FqaNpQ=="

# il messaggio dopo l'invio, nello script comune, parla dell'estratto: qui va cambiato
ESITO_ESTRATTO = ("Manca un passo: ti abbiamo mandato una email, premi il link di conferma e ti arriva "
                  "l\u2019estratto. Se non la vedi, guarda nella cartella spam.")
ESITO_BONUS = "Fatto. Ti scriviamo appena è pronto il prossimo materiale."

BONUS = """  <main id="contenuto">

  <section class="hero hero-stretto hero-doc">
    <div class="wrap">
      <div>
        <p class="eyebrow">Per chi legge «È un tuo diritto»</p>
        <h1>Le lettere e le scadenze, pronte da stampare.</h1>
        <p class="lead">Due file da scaricare subito. Sono gratuiti e non ti chiediamo nessun dato.</p>
      </div>
    </div>
  </section>

  <section class="doc-wide">
    <div class="wrap">

      <h2>1. Le cinque lettere</h2>
      <p>Sono le lettere in fondo al libro, in formato Word: licenziamento, bolletta prescritta, debito che non riconosci, stipendio in ritardo, prodotto difettoso. Completi le parti fra parentesi, stampi, firmi e spedisci.</p>
      <p><a class="btn btn-primary" href="E-un-tuo-diritto_cinque-lettere.docx" download>Scarica le lettere (Word)</a></p>

      <h2>2. Il foglio delle scadenze</h2>
      <p>Le date da non perdere su lavoro, pensione, famiglia, eredità, multe e casa. Accanto a ognuna c'è il numero della scheda da aprire. È un foglio A4, fronte e retro.</p>
      <p><a class="btn btn-primary" href="E-un-tuo-diritto_scadenze-2027.pdf" download>Scarica le scadenze (PDF)</a></p>

      <p class="nota">Lettere e scadenze seguono le regole generali conosciute al 29 dicembre 2026. Non sostituiscono il parere di un professionista: se la somma è alta o il termine sta per finire, chiedi a un patronato, a un sindacato o a un avvocato.</p>

      <div class="rimandi">
        <h2>Vuoi altri contenuti bonus?</h2>
        <p>Lasciaci la tua email: ti mandiamo le nuove lettere e gli aggiornamenti, quando una regola del libro cambia. È gratis e ti disiscrivi quando vuoi.</p>
        <p><a class="btn btn-primary" href="iscrizione.html">Lascia la tua email</a></p>
      </div>

      <p style="margin-top:32px">Hai trovato un errore? Scrivi a <a href="mailto:info@normaria.net">info@normaria.net</a> e indica la scheda.</p>

    </div>
  </section>

  </main>"""

ISCRIZIONE = f"""  <main id="contenuto">

  <section class="section-dark">
    <div class="wrap">
      <div class="estratto-grid">
        <div>
          <p class="eyebrow">Per chi legge «È un tuo diritto»</p>
          <h1>Ti mandiamo i prossimi contenuti bonus.</h1>
          <p>Lascia la tua email e ricevi:</p>
          <ul class="dentro">
            <li>nuove lettere pronte da compilare</li>
            <li>gli aggiornamenti, quando una regola del libro cambia</li>
            <li>le novità sui libri Normaria</li>
          </ul>
          <p class="dentro-nota">Scriviamo solo quando c'è qualcosa di utile. Ti disiscrivi con un clic.</p>
        </div>
        <div>
      <form class="signup" id="modulo-bonus" method="POST" action="{MODULO_BONUS}"
            target="brevo-modulo-bonus" accept-charset="utf-8">
        <div class="signup-riga">
          <input type="email" name="EMAIL" required autocomplete="email"
                 placeholder="La tua email" aria-label="Il tuo indirizzo email">
          <button type="submit" class="btn btn-light">Iscrivimi</button>
        </div>
        <!-- campo trappola per i robot: resta vuoto -->
        <input type="text" name="email_address_check" value="" tabindex="-1"
               autocomplete="off" aria-hidden="true" class="trappola">
        <input type="hidden" name="locale" value="it">
        <input type="hidden" name="html_type" value="simple">
        <label class="consenso">
          <input type="checkbox" required name="consenso">
          <span>Acconsento a ricevere via email i nuovi contenuti bonus e le novità sui
          libri Normaria. Ho letto l'<a href="../privacy.html">informativa sulla
          privacy</a> e so che posso disiscrivermi in qualsiasi momento.</span>
        </label>
        <p class="esito" role="status" hidden></p>
      </form>
      <iframe name="brevo-modulo-bonus" class="trappola" title="invio del modulo" aria-hidden="true"></iframe>
          <p style="margin-top:28px;font-size:15px"><a href="./" style="color:#F5F0E6">← Torna ai file da scaricare</a></p>
        </div>
      </div>
    </div>
  </section>

  </main>"""


def main():
    c = RADICE / CARTELLA
    c.mkdir(exist_ok=True)
    (c / "index.html").write_text(comune.pagina(
        titolo="Lettere e scadenze di «È un tuo diritto» — Normaria",
        descrizione="Le cinque lettere in Word e il foglio delle scadenze del libro "
                    "«È un tuo diritto», da scaricare gratis.",
        canonico=f"{comune.SITO}/{CARTELLA}/", attiva="", corpo=BONUS, su="../", extra=NOINDEX),
        encoding="utf-8")
    (c / "iscrizione.html").write_text(comune.pagina(
        titolo="Ricevi i prossimi materiali — Normaria",
        descrizione="Lascia la tua email per ricevere nuove lettere e aggiornamenti "
                    "del libro «È un tuo diritto».",
        canonico=f"{comune.SITO}/{CARTELLA}/iscrizione.html", attiva="", corpo=ISCRIZIONE,
        su="../", extra=NOINDEX).replace(ESITO_ESTRATTO, ESITO_BONUS), encoding="utf-8")
    print("Fatto: pagine riservate ai lettori del libro")


if __name__ == "__main__":
    main()
