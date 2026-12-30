# -*- coding: utf-8 -*-
"""
Le parti uguali su tutte le pagine del sito: intestazione, menu e piede.

Stanno qui una volta sola, così un cambiamento al menu si riflette
ovunque senza doverlo riscrivere pagina per pagina.
"""

import html
from datetime import date

SITO = "https://normaria.net"

# le voci del menu, in ordine. La chiave serve a evidenziare la pagina attiva.
VOCI = [
    ("metodo",   "Il metodo",         "/metodo.html"),
    ("catalogo", "Catalogo",          "/#catalogo"),
    ("articoli", "Articoli",          "/articoli.html"),
    ("video",    "Video",             "/video.html"),
    ("estratto", "Estratto gratuito", "/#estratto"),
    ("en",       "English",           "/en/"),
]

FONT = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '  <link href="https://fonts.googleapis.com/css2?family=Spectral:wght@400;600;700'
    '&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600'
    '&display=swap" rel="stylesheet">'
)


def menu(attiva, su=""):
    voci = []
    for chiave, testo, href in VOCI:
        classe = ' class="attiva"' if chiave == attiva else ""
        # gli indirizzi che cominciano con "/" partono dalla radice del sito:
        # non vanno preceduti dai "../" delle pagine dentro una cartella
        pre = "" if href.startswith("/") else su
        voci.append(f'          <a href="{pre}{href}"{classe}>{testo}</a>')
    return "\n".join(voci)


# ---------------------------------------------------------------- estratto
#
# ATTENZIONE all'indirizzo qui sotto: il token finisce con due segni "=" e
# vanno tenuti. Sono la chiusura di una codifica base64: se si troncano,
# Brevo risponde "Invalid token" e l'iscrizione non arriva mai, senza che il
# visitatore se ne accorga. È esattamente l'errore che ci è costato due giorni.

MODULO = ("https://7afa150f.sibforms.com/serve/"
          "MUIFABosbj4hT2Yvsj0W-kZ0voENwylTou3RlSRGPmx-CRmm-NXQyfma-gCysB2WYgqjTDdk8Yj9QktUwY8iBF2Jvp4zGc51-vW1M0_Hl1"
          "pcVZ4MA135X7Zv0vALkcWuTj3XOXZUmFqyLIVO2hv0wUM6wGn0SSHSZQYiZDmziZ9SyDg-RjenrLE1v56bJdmjJxRuJQoFamgJHIzK8Q==")

# Modulo gemello: stessa iscrizione, ma aggiunge il contatto anche alla lista
# «Estratto - consenso spiegazioni e manuali» (#10), da cui partono le tre
# email successive. Si usa solo se il visitatore spunta la seconda casella.
MODULO_SPIEGAZIONI = ("https://7afa150f.sibforms.com/serve/"
          "MUIFAHEEC9pgHQGaEngoCtQuFBgee6m3aCpwz_TMAnkhaiyCb8Uc0P_F1pU-TY2doTTjsshfKi5zUtPira-d47FwyhVzs__1aG33uq5Rb50D"
          "Xiopjc8mzXPhLHq_oj4_Z_380fTrvFkaVGY7CcMeY5tHaAO9UDmlSihEzOym-o9q_eCExal9W0HPrViU27MPALoWOVA7xeMwGr1Xjw==")

ESTRATTO = "estratto/normaria-estratto-diritto-amministrativo-2026.pdf"


def modulo(su="", id_form="modulo-estratto"):
    """Il modulo per ricevere l'estratto.

    L'invio va a Brevo dentro un riquadro nascosto, così il visitatore resta
    sul sito: è il modo che Brevo accetta senza caricare suoi script.
    """
    return f"""      <form class="signup" id="{id_form}" method="POST" action="{MODULO}"
            data-spiegazioni="{MODULO_SPIEGAZIONI}"
            target="brevo-{id_form}" accept-charset="utf-8">
        <div class="signup-riga">
          <input type="email" name="EMAIL" required autocomplete="email"
                 placeholder="La tua email" aria-label="Il tuo indirizzo email">
          <button type="submit" class="btn btn-light">Ricevi l'estratto</button>
        </div>
        <!-- campo trappola per i robot: resta vuoto -->
        <input type="text" name="email_address_check" value="" tabindex="-1"
               autocomplete="off" aria-hidden="true" class="trappola">
        <input type="hidden" name="locale" value="it">
        <input type="hidden" name="html_type" value="simple">
        <!-- la pagina del sito da cui parte l'iscrizione: la scrive lo script all'invio -->
        <input type="hidden" name="PROVENIENZA" value="">
        <label class="consenso">
          <input type="checkbox" required name="consenso">
          <span>Acconsento a ricevere l'estratto in PDF via email. Ho letto
          l'<a href="{su}privacy.html">informativa sulla privacy</a> e so che posso
          disiscrivermi in qualsiasi momento.</span>
        </label>
        <label class="consenso">
          <input type="checkbox" class="consenso-spiegazioni">
          <span>Voglio ricevere anche spiegazioni di diritto e informazioni sui
          manuali Normaria. (Facoltativo)</span>
        </label>
        <p class="esito" role="status" hidden></p>
      </form>
      <iframe name="brevo-{id_form}" class="trappola" title="invio del modulo" aria-hidden="true"></iframe>"""


SCRIPT_MODULO = """
  <script>
    // l'invio finisce nel riquadro nascosto: il messaggio lo mostriamo qui
    document.querySelectorAll('form.signup').forEach(function (f) {
      var inviato = false;
      var telaio = document.getElementsByName(f.target)[0];
      var spiegazioni = f.querySelector('.consenso-spiegazioni');
      f.addEventListener('submit', function () {
        inviato = true;
        var provenienza = f.querySelector('input[name=PROVENIENZA]');
        if (provenienza) provenienza.value = location.pathname;
        // la seconda casella e' facoltativa: solo chi la spunta passa dal modulo
        // che iscrive anche alle spiegazioni
        if (spiegazioni && spiegazioni.checked) f.action = f.dataset.spiegazioni;
        f.querySelector('button[type=submit]').disabled = true;
      });
      if (telaio) {
        telaio.addEventListener('load', function () {
          if (!inviato) return;
          var esito = f.querySelector('.esito');
          f.querySelector('.signup-riga').hidden = true;
          f.querySelectorAll('.consenso').forEach(function (c) { c.hidden = true; });
          esito.className = 'esito riuscito';
          esito.textContent = 'Manca un passo: ti abbiamo mandato una email, premi il link di conferma e ti arriva l\u2019estratto. Se non la vedi, guarda nella cartella spam.';
          esito.hidden = false;
        });
      }
    });
  </script>"""


# Lo script che avvia i video solo al clic. Sta qui perché finisce in fondo a
# tutte le pagine: le schede video ci sono in home e nella pagina video, e uno
# script che non trova schede semplicemente non fa nulla.
SCRIPT_VIDEO = """
  <script>
    // Finche' nessuno clicca, di YouTube sul sito non c'e' nulla.
    document.querySelectorAll('.video').forEach(function (riquadro) {
      var bottone = riquadro.querySelector('.video-avvia');
      if (!bottone) return;
      bottone.addEventListener('click', function () {
        var telaio = document.createElement('iframe');
        telaio.src = 'https://www.youtube-nocookie.com/embed/' +
                     riquadro.getAttribute('data-video') +
                     '?autoplay=1&rel=0&modestbranding=1';
        telaio.title = bottone.getAttribute('aria-label') || 'video';
        telaio.loading = 'lazy';
        telaio.allow = 'accelerometer; autoplay; encrypted-media; picture-in-picture';
        telaio.setAttribute('allowfullscreen', '');
        telaio.className = 'video-telaio';
        riquadro.replaceChildren(telaio);
      });
    });
  </script>"""


def testa(attiva, su=""):
    """Intestazione + menu. `su` è '../' per le pagine dentro una cartella."""
    return f"""  <a class="salta" href="#contenuto">Vai al contenuto</a>
  <header class="site-header">
    <div class="wrap">
      <a href="/" class="brand">Normaria<small>Edizioni</small></a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="menu"
              aria-label="Apri il menu"><span></span><span></span><span></span></button>
      <nav class="nav" id="menu">
{menu(attiva, su)}
      </nav>
    </div>
  </header>"""


def piede(su=""):
    return f"""  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <p class="brand-f">Normaria Edizioni</p>
          <p>Manuali normativi per chi prepara i concorsi pubblici. Un metodo, molte materie.</p>
        </div>
        <div>
          <h4>Naviga</h4>
          <ul>
            <li><a href="{su}metodo.html">Il metodo</a></li>
            <li><a href="/#catalogo">Catalogo</a></li>
            <li><a href="{su}articoli.html">Articoli</a></li>
            <li><a href="{su}video.html">Video</a></li>
            <li><a href="/#estratto">Estratto gratuito</a></li>
            <li><a href="/en/" hreflang="en" lang="en">English catalog</a></li>
          </ul>
        </div>
        <div>
          <h4>Legale</h4>
          <ul>
            <li><a href="{su}privacy.html">Privacy policy</a></li>
            <li><a href="{su}cookie.html">Cookie policy</a></li>
          </ul>
        </div>
      </div>
      <div class="legal">
        Normaria Edizioni è un marchio di autopubblicazione: i manuali sono pubblicati e venduti su Amazon.<br>
        Contatti: <a href="mailto:info@normaria.net">info@normaria.net</a> ·
        <a href="https://www.instagram.com/publisher_it/" target="_blank" rel="noopener">Instagram</a> ·
        <a href="https://www.youtube.com/@PublisherITA" target="_blank" rel="noopener">YouTube</a> ·
        © {date.today().year} Normaria Edizioni. Tutti i diritti riservati.
      </div>
    </div>
  </footer>

  <script>
    // apre e chiude il menu sul telefono
    (function () {{
      var b = document.querySelector('.nav-toggle');
      var m = document.getElementById('menu');
      if (!b || !m) return;
      b.addEventListener('click', function () {{
        var aperto = m.classList.toggle('aperto');
        b.setAttribute('aria-expanded', aperto);
        b.setAttribute('aria-label', aperto ? 'Chiudi il menu' : 'Apri il menu');
      }});
      m.addEventListener('click', function (e) {{
        if (e.target.tagName === 'A') {{ m.classList.remove('aperto');
          b.setAttribute('aria-expanded', 'false'); }}
      }});
    }})();
  </script>""" + SCRIPT_MODULO + SCRIPT_VIDEO


def pagina(titolo, descrizione, canonico, attiva, corpo, su="", extra="", tipo="website"):
    """Una pagina completa del sito."""
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(titolo)}</title>
  <meta name="description" content="{html.escape(descrizione)}">
  <link rel="canonical" href="{canonico}">

  <meta property="og:type" content="{tipo}">
  <meta property="og:title" content="{html.escape(titolo)}">
  <meta property="og:description" content="{html.escape(descrizione)}">
  <meta property="og:url" content="{canonico}">
  <meta property="og:locale" content="it_IT">

  {FONT}
  <link rel="stylesheet" href="{su}style.css">
{extra}</head>
<body>

{testa(attiva, su)}

{corpo}

{piede(su)}
</body>
</html>
"""


def sostituisci(testo, nome, contenuto):
    """Riscrive la parte fra i segnalibri <!-- NOME:INIZIO --> e <!-- NOME:FINE -->."""
    import re
    import sys
    inizio, fine = f"<!-- {nome}:INIZIO -->", f"<!-- {nome}:FINE -->"
    schema = re.compile(re.escape(inizio) + r".*?" + re.escape(fine), re.S)
    if not schema.search(testo):
        sys.exit(f"ERRORE: segnalibri {nome} non trovati")
    return schema.sub(f"{inizio}\n{contenuto}\n{fine}", testo, count=1)
