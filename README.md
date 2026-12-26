<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Libero / Virgilio / Tiscali — Creazione Automatizzata</title>
<style>
  :root {
    --bg: #0d1117;
    --bg-alt: #161b22;
    --border: #30363d;
    --text: #c9d1d9;
    --text-muted: #8b949e;
    --accent: #58a6ff;
    --accent-2: #3fb950;
    --warn: #d29922;
    --danger: #f85149;
    --code-bg: #1f242c;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    line-height: 1.6;
    font-size: 16px;
  }
  .container {
    max-width: 980px;
    margin: 0 auto;
    padding: 32px 24px 80px;
  }
  h1, h2, h3, h4 {
    color: #fff;
    line-height: 1.25;
    margin-top: 2em;
    margin-bottom: 0.6em;
  }
  h1 {
    font-size: 2.2em;
    border-bottom: 2px solid var(--border);
    padding-bottom: 0.3em;
    margin-top: 0;
  }
  h2 {
    font-size: 1.6em;
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.3em;
  }
  h3 { font-size: 1.25em; }
  a { color: var(--accent); text-decoration: none; }
  a:hover { text-decoration: underline; }
  p { margin: 0.8em 0; }
  code {
    background: var(--code-bg);
    padding: 0.15em 0.4em;
    border-radius: 4px;
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: 0.9em;
    color: #e6edf3;
  }
  pre {
    background: var(--code-bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 16px;
    overflow-x: auto;
    font-size: 0.9em;
  }
  pre code {
    background: transparent;
    padding: 0;
    color: #e6edf3;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin: 1.2em 0;
    font-size: 0.92em;
    display: block;
    overflow-x: auto;
  }
  table thead {
    background: var(--bg-alt);
  }
  th, td {
    border: 1px solid var(--border);
    padding: 10px 12px;
    text-align: left;
    vertical-align: top;
  }
  th {
    color: #fff;
    font-weight: 600;
  }
  tr:nth-child(even) td { background: #11161d; }
  ul, ol { padding-left: 1.4em; }
  li { margin: 0.3em 0; }
  blockquote {
    border-left: 4px solid var(--warn);
    background: rgba(210, 153, 34, 0.1);
    margin: 1em 0;
    padding: 0.8em 1.2em;
    border-radius: 0 6px 6px 0;
    color: #e3b341;
  }
  .badge {
    display: inline-block;
    padding: 0.2em 0.6em;
    border-radius: 999px;
    font-size: 0.75em;
    font-weight: 600;
    margin-left: 0.4em;
    vertical-align: middle;
  }
  .badge-new { background: var(--accent-2); color: #0d1117; }
  .badge-upd { background: var(--accent); color: #0d1117; }
  .badge-legacy { background: #6e7681; color: #fff; }
  .box {
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 18px 22px;
    margin: 1.4em 0;
    background: var(--bg-alt);
  }
  .box h3 { margin-top: 0; }
  .box-info { border-left: 4px solid var(--accent); }
  .box-success { border-left: 4px solid var(--accent-2); }
  .box-warn { border-left: 4px solid var(--warn); }
  .box-danger { border-left: 4px solid var(--danger); }
  .faq-item {
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 18px;
    margin: 0.8em 0;
    background: var(--bg-alt);
  }
  .faq-item strong { color: #fff; display: block; margin-bottom: 0.4em; }
  .footer {
    margin-top: 3em;
    padding-top: 1.5em;
    border-top: 1px solid var(--border);
    color: var(--text-muted);
    font-size: 0.9em;
  }
  .toc {
    background: var(--bg-alt);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 22px;
    margin: 1.5em 0;
  }
  .toc ul { list-style: none; padding-left: 0; }
  .toc li { margin: 0.3em 0; }
  .toc a { color: var(--accent); }
  @media (max-width: 640px) {
    h1 { font-size: 1.7em; }
    h2 { font-size: 1.35em; }
    .container { padding: 20px 14px 60px; }
    table { font-size: 0.85em; }
  }
</style>
</head>
<body>
<div class="container">

<h1>Libero / Virgilio / Tiscali — Creazione Automatizzata</h1>

<p>Creazione automatizzata delle email di <strong>Libero</strong>, <strong>Virgilio</strong> e <strong>Tiscali</strong>. Supporta due metodi:</p>
<ul>
  <li><strong>browser</strong> — navigazione tramite CloakBrowser + Playwright (metodo classico, v1.0)</li>
  <li><strong>curl</strong> — richieste HTTP dirette tramite curl_cffi + 2Captcha (nuovo in v1.1)</li>
</ul>
<p>OTP via OnlineSim, proxy Webshare opzionale, risoluzione captcha tramite 2Captcha (in <code>curl</code> sempre, in <code>browser</code> opzionale).</p>

<blockquote>
  ⚠️ Leggi <code>DISCLAIMER.md</code> prima di usare. L'uso è a tuo rischio: la creazione automatizzata di account viola quasi certamente i Termini di Servizio dei provider.
</blockquote>

<div class="toc">
  <strong>Indice</strong>
  <ul>
    <li><a href="#novita">🆕 Novità v1.1 (Rev 5)</a></li>
    <li><a href="#requisiti">📋 Requisiti</a></li>
    <li><a href="#installazione">🚀 Installazione</a></li>
    <li><a href="#aggiornamento">🔄 Aggiornamento alla Rev 5</a></li>
    <li><a href="#cloakbrowser">🔑 CloakBrowser — Licenza</a></li>
    <li><a href="#come-funziona">⚙️ Come funziona</a></li>
    <li><a href="#file">🧩 File del progetto</a></li>
    <li><a href="#faq">❓ FAQ</a></li>
    <li><a href="#licenza">📄 Licenza</a></li>
  </ul>
</div>

<h2 id="novita">🆕 Novità v1.1 (Rev 5)</h2>

<p>La <strong>Rev 5</strong> introduce due funzionalità principali:</p>
<ol>
  <li><strong>Salvataggio cookie di sessione + proxy</strong> — lo script salva i cookie di sessione insieme al proxy utilizzato (se presente) in <code>cookies/USERNAME.json</code>. In questo modo è possibile riutilizzare la sessione in una visita successiva <strong>senza perdere il proxy</strong>, mantenendo l'autenticazione.</li>
  <li><strong>Nuovo script <code>processa_account_creati.py</code></strong> — automazione con CloakBrowser che legge gli account da <code>account_creati.txt</code>, esegue il login su <code>login.libero.it</code> (o Virgilio) e attiva l'account visitando la pagina mail. Gestisce banner cookie e pulsanti Annulla/Fine (anche dentro iframe).</li>
</ol>

<h3>Tabella comparativa versioni</h3>
<table>
  <thead>
    <tr>
      <th>Funzione</th>
      <th>v1.0</th>
      <th>v1.1 (Base)</th>
      <th>v1.1 (Rev 3)</th>
      <th>v1.1 (Rev 4)</th>
      <th>v1.1 (Rev 5)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Provider supportati</td><td>Libero, Virgilio</td><td>Libero, Virgilio</td><td>Libero, Virgilio, Tiscali</td><td>Libero, Virgilio, Tiscali</td><td>Libero, Virgilio, Tiscali</td></tr>
    <tr><td>Metodo registrazione</td><td>solo browser</td><td>browser oppure curl</td><td>Invariato (Tiscali solo curl)</td><td>Invariato</td><td>Invariato</td></tr>
    <tr><td>Captcha v2 in browser</td><td>manuale</td><td>opzionale 2Captcha</td><td>Invariato</td><td>Invariato</td><td>Invariato</td></tr>
    <tr><td>Captcha v2/v3 in curl</td><td>non previsto</td><td>2Captcha automatico</td><td>Invariato</td><td>Invariato</td><td>Invariato</td></tr>
    <tr><td>Check username</td><td>no</td><td>sì (scarta/suggerito/errore)</td><td>Invariato</td><td>Invariato</td><td>Invariato</td></tr>
    <tr><td>Fallback numero (curl)</td><td>no</td><td>sì (numero fisso o solo fallback)</td><td>Invariato</td><td>Invariato</td><td>Invariato</td></tr>
    <tr><td>Gestione Cookie Iubenda</td><td>Automatica</td><td>Playwright Headless</td><td>Manuale da config.txt + Estensione Browser</td><td>Selezionabile: Manuale (Si) o No-Cookie (No)</td><td>Invariato</td></tr>
    <tr><td>Salvataggio cookie + proxy</td><td>no</td><td>no</td><td>no</td><td>no</td><td><strong>Sì</strong> (cookie di sessione + proxy in <code>cookies/USERNAME.json</code>)</td></tr>
    <tr><td>Script <code>processa_account_creati.py</code></td><td>no</td><td>no</td><td>no</td><td>no</td><td><strong>Sì</strong> (login/attivazione account con CloakBrowser)</td></tr>
  </tbody>
</table>

<div class="box box-info">
  <h3>🍪 Gestione Cookie Selezionabile (Rev 4, invariata in Rev 5)</h3>
  <p>A partire dalla Rev 4 è possibile scegliere in <code>config.txt</code> come gestire il consenso Iubenda:</p>
  <pre><code>USO_COOKIE_MANUALE = Si   # flusso classico (Playwright + MANUAL_IOLCMP_VALUE)
USO_COOKIE_MANUALE = No   # flusso no-cookie (curl puro, niente Playwright)</code></pre>
  <ul>
    <li><strong>Si</strong>: comportamento identico alla Rev 3. Per <code>curl</code> viene avviato un browser headless che accetta il banner e inietta <code>MANUAL_IOLCMP_VALUE</code> nella sessione. Per <code>browser</code> il cookie manuale viene aggiunto al contesto.</li>
    <li><strong>No</strong>: nessun browser headless, nessun <code>MANUAL_IOLCMP_VALUE</code>. La sessione <code>curl_cffi</code> parte direttamente dalla pagina di registrazione. Se il server richiede il consenso, la registrazione può fallire: in quel caso torna a <code>Si</code>.</li>
  </ul>
</div>

<div class="box box-success">
  <h3>💾 Salvataggio Cookie di Sessione + Proxy (Rev 5)</h3>
  <p>Con la Rev 5, al termine della registrazione (o del login) i cookie di sessione vengono salvati in <code>cookies/USERNAME.json</code> <strong>insieme al proxy utilizzato</strong> (se configurato). Questo permette di:</p>
  <ul>
    <li>Riutilizzare la sessione in una visita successiva <strong>senza perdere il proxy</strong>.</li>
    <li>Mantenere l'autenticazione tra una esecuzione e l'altra.</li>
    <li>Evitare di dover rifare il login da zero.</li>
  </ul>
  <p>Il file JSON contiene i cookie e i dettagli del proxy (host, porta, username, password) in modo che lo script possa ricreare lo stesso contesto di navigazione.</p>
</div>

<div class="box box-success">
  <h3>🤖 <code>processa_account_creati.py</code> (Rev 5)</h3>
  <p>Nuovo script che automatizza il <strong>login e l'attivazione</strong> degli account creati:</p>
  <ul>
    <li>Legge gli account da <code>account_creati.txt</code> (formato: <code>DATA | PROVIDER | USERNAME | PASSWORD | ...</code>).</li>
    <li>Per ogni account, apre CloakBrowser su <code>https://login.libero.it/</code>.</li>
    <li>Accetta il banner cookie (iubenda) se presente.</li>
    <li>Inserisce username e password, clicca "Avanti".</li>
    <li>Attende il caricamento della pagina mail (<code>mail1.libero.it/appsuite/</code>).</li>
    <li>Gestisce i pulsanti <strong>Annulla/Fine</strong> che compaiono dopo il login (cercandoli in tutti i frame, iframe inclusi).</li>
    <li>Attende un tempo casuale (1–8s) prima di chiudere, per simulare comportamento umano.</li>
    <li>Pausa tra un account e il successivo (3–8s).</li>
  </ul>
  <p>Questo script è utile per <strong>attivare</strong> gli account appena creati (visitando la pagina mail) e per verificare che le credenziali funzionino.</p>
</div>

<h3>📧 Provider supportati (invariato dalla Rev 3)</h3>
<ul>
  <li><strong>Libero</strong> e <strong>Virgilio</strong>: metodo <code>browser</code> o <code>curl</code>.</li>
  <li><strong>Tiscali</strong>: solo metodo <code>curl</code>. La gestione dei cookie iniziali avviene automaticamente tramite browser headless all'avvio (indipendente da <code>USO_COOKIE_MANUALE</code>).</li>
  <li>Per Tiscali usa esclusivamente la <strong>Provincia</strong> (sigla di 2 lettere): <code>R</code> per una sigla casuale da <code>com_prov.json</code>, oppure specifica direttamente <code>RM</code>, <code>MI</code>, ecc.</li>
</ul>

<p>I file delle versioni precedenti (<code>v1.1._rev4.py</code>, <code>v1.1._rev3.py</code>, <code>v1.1._rev3_bonus.py</code>, <code>v1.1._rev2.py</code>, <code>v1.0.py</code>) restano nel repository per chi vuole usare le versioni precedenti.</p>

<h2 id="requisiti">📋 Requisiti</h2>
<ul>
  <li>Python 3.9+</li>
  <li>Account OnlineSim con credito (per SMS)</li>
  <li>(Opzionale) Account Webshare per proxy</li>
  <li>(Opzionale) Account 2Captcha con credito — obbligatorio in <code>curl</code>, opzionale in <code>browser</code></li>
</ul>

<p><strong>Nota per il metodo <code>curl</code></strong>: serve la libreria Python <code>curl_cffi</code>, che puoi installare con:</p>
<pre><code>pip install curl_cffi --upgrade</code></pre>
<p>Funziona su Linux, macOS e Windows senza configurazioni aggiuntive. Se usi solo <code>METODO = browser</code>, non è necessaria.</p>

<p><strong>Nota Rev 4/5</strong>: con <code>USO_COOKIE_MANUALE = No</code> non serve Playwright per il metodo <code>curl</code>. Lo script lo richiede solo con <code>USO_COOKIE_MANUALE = Si</code>.</p>

<p><strong>Nota Rev 5</strong>: per <code>processa_account_creati.py</code> serve <strong>CloakBrowser</strong> (vedi sezione licenza).</p>

<h2 id="installazione">🚀 Installazione</h2>

<h3>1. Installa Python</h3>
<p>Da <a href="https://www.python.org/downloads/" target="_blank">https://www.python.org/downloads/</a> — spunta "Add Python to PATH".</p>

<h3>2. Scarica il progetto</h3>
<pre><code>git clone https://github.com/palianitsia/Libero---Virgilio-Automazione-Email.git
cd Libero---Virgilio-Automazione-Email</code></pre>
<p>Se non usi git: <strong>Code → Download ZIP</strong> e scompatta.</p>

<h3>3. Installa dipendenze</h3>
<pre><code>pip install -r requirements.txt</code></pre>

<h3>4. Configura</h3>
<pre><code>copy config.example.txt config.txt    # Windows
cp config.example.txt config.txt      # Linux/macOS</code></pre>
<p>Apri <code>config.txt</code> e compila almeno:</p>
<pre><code>METODO = browser          # oppure curl
ONLINESIM_API_KEY = "la_tua_chiave"
PROVIDER = "libero"       # oppure virgilio, tiscali

# Rev 4/5: gestione cookie
USO_COOKIE_MANUALE = Si   # Si = Playwright + MANUAL_IOLCMP_VALUE, No = curl puro
MANUAL_IOLCMP_VALUE = "incolla_qui_il_tuo_cookie_iolcmp-exp"  # usato solo se USO_COOKIE_MANUALE = Si

# Solo se METODO = curl, oppure se vuoi il captcha automatico in browser
2CAPTCHA_API_KEY = "la_tua_chiave_2captcha"
Risolvi captcha con 2captcha (browser) = Si</code></pre>

<h3>5. Aggiungi account</h3>
<p>Copia <code>dati_account.example.txt</code> in <code>dati_account.txt</code> e inserisci le righe nel formato:</p>
<pre><code>USERNAME-PASSWORD-NOME-COGNOME-DD/MM/AAAA-M|F-COMUNE</code></pre>
<p>Usa <code>R</code> come comune per sceglierne uno casuale da <code>com_prov.json</code>. Per Tiscali, il comune deve essere nel formato <code>Città (SIGLA)</code> oppure direttamente la sigla (<code>RM</code>, <code>MI</code>).</p>
<p>Esempio:</p>
<pre><code>mariorossi92-Password123!-Mario-Rossi-12/03/1992-M-R</code></pre>

<h3>6. Avvia</h3>
<p><strong>v1.1 Rev 5 (Consigliata)</strong> — creazione account:</p>
<pre><code>python "Libero-Virglio-Tiscali-Creazione Automatizzata v1.1._rev5.py"</code></pre>

<p><strong>v1.1 Rev 5</strong> — login/attivazione account creati:</p>
<pre><code>python processa_account_creati.py</code></pre>

<p><strong>v1.1 Rev 4 (Legacy)</strong>:</p>
<pre><code>python "Libero-Virglio-Tiscali-Creazione Automatizzata v1.1._rev4.py"</code></pre>

<p><strong>v1.1 Rev 3 Bonus (Legacy - senza flag cookie)</strong>:</p>
<pre><code>cd v1.1_rev3_bonus
python "Libero-Virglio Creazione Automatizzata v1.1._rev3_bonus.py"</code></pre>

<p><strong>v1.1 Rev 3 Standard</strong>:</p>
<pre><code>python "Libero-Virglio Creazione Automatizzata v1.1._rev3.py"</code></pre>

<p><strong>v1.1 Rev 2 (Legacy - Cookie Auto)</strong>:</p>
<pre><code>python "Libero-Virglio Creazione Automatizzata v1.1._rev2.py"</code></pre>

<p><strong>v1.0 (Legacy Browser)</strong>:</p>
<pre><code>python "Libero-Virglio Creazione Automatizzata v1.0.py"</code></pre>

<h2 id="aggiornamento">🔄 Aggiornamento alla v1.1 Rev 5</h2>
<p>La Rev 5 estende la Rev 4 con:</p>
<ul>
  <li><strong>Salvataggio cookie di sessione + proxy</strong> in <code>cookies/USERNAME.json</code> (per riutilizzo senza perdita del proxy).</li>
  <li><strong>Nuovo script <code>processa_account_creati.py</code></strong> per login/attivazione account.</li>
</ul>
<p>Passaggi:</p>
<ol>
  <li>Usa lo script <code>Libero-Virglio-Tiscali-Creazione Automatizzata v1.1._rev5.py</code>.</li>
  <li>Configura <code>PROVIDER</code> (<code>libero</code>, <code>virgilio</code>, <code>tiscali</code>).</li>
  <li>Scegli la modalità cookie (<code>USO_COOKIE_MANUALE = Si</code> o <code>No</code>).</li>
  <li>Avvia lo script. Gestisce automaticamente Libero/Virgilio/Tiscali e salva cookie+proxy.</li>
  <li>Per attivare gli account creati, esegui <code>processa_account_creati.py</code>.</li>
</ol>
<p>Il <code>config.txt</code> viene aggiornato al primo avvio: le chiavi nuove vengono aggiunte, i valori esistenti e le chiavi custom preservati.</p>

<h2 id="cloakbrowser">🔑 CloakBrowser — Come ottenere la licenza</h2>
<p>Necessario solo con <code>METODO = browser</code> e per <code>processa_account_creati.py</code>. Lo script usa CloakBrowser per il browser. Si installa con <code>pip</code> ma il binario Chromium (scaricato al primo avvio) richiede una licenza.</p>

<h3>Installazione</h3>
<pre><code>pip install cloakbrowser</code></pre>
<p>Il binario viene scaricato automaticamente in <code>~/.cloakbrowser/</code> al primo utilizzo.</p>

<h3>Come ottenere la licenza</h3>

<p><strong>Opzione A — Build gratuita v146 (nessuna chiave)</strong><br>
Non devi fare nulla. Se non configuri nulla, CloakBrowser usa la build v146 scaricata da GitHub Releases, senza bisogno di chiave.</p>

<p><strong>Opzione B — Build recente gratuita (1 sessione)</strong></p>
<ol>
  <li>Vai su <a href="https://cloakbrowser.dev/free" target="_blank">https://cloakbrowser.dev/free</a></li>
  <li>Fai login con GitHub</li>
  <li>Ottieni una chiave gratuita <code>cb_...</code></li>
  <li>Attivala in uno di questi modi:</li>
</ol>
<pre><code># Metodo 1: login da terminale
cloakbrowser login

# Metodo 2: variabile d'ambiente
export CLOAKBROWSER_LICENSE_KEY=cb_xxxxxxxx     # Linux/macOS
$env:CLOAKBROWSER_LICENSE_KEY="cb_xxxxxxxx"    # Windows PowerShell</code></pre>
<p>Questa modalità dà 1 sessione browser simultanea.</p>

<p><strong>Opzione C — Pro (a pagamento)</strong><br>
Sessioni multiple. Chiave da <a href="https://cloakbrowser.dev" target="_blank">https://cloakbrowser.dev</a>.</p>

<blockquote>
  Se usi solo <code>METODO = curl</code> con <code>USO_COOKIE_MANUALE = No</code>, CloakBrowser e Playwright non servono affatto. Per <code>processa_account_creati.py</code> CloakBrowser è invece necessario.
</blockquote>

<h2 id="come-funziona">⚙️ Come funziona (in breve)</h2>

<h3>Metodo <code>browser</code> (v1.0 + v1.1 Rev 5)</h3>
<ol>
  <li>Legge <code>config.txt</code> e <code>dati_account.txt</code>.</li>
  <li>Apre il browser (CloakBrowser) sulla pagina di registrazione.</li>
  <li>Se <code>USO_COOKIE_MANUALE = Si</code>, inietta <code>iolcmp-exp</code> dal config.</li>
  <li>Compila i 3 step: credenziali → dati anagrafici → numero di telefono.</li>
  <li>Se compare il captcha v2 e <code>Risolvi captcha con 2captcha (browser) = Si</code>, lo risolve con 2Captcha; altrimenti attende l'intervento manuale.</li>
  <li>Richiede un numero a OnlineSim, attende l'SMS, inserisce il PIN.</li>
  <li><strong>Salva i cookie di sessione + proxy in <code>cookies/USERNAME.json</code></strong> (Rev 5).</li>
  <li>Sposta gli account creati in <code>account_creati.txt</code>.</li>
</ol>

<h3>Metodo <code>curl</code> (v1.1 Rev 5)</h3>
<ol>
  <li>Legge <code>config.txt</code> e <code>dati_account.txt</code>.</li>
  <li>Apre una sessione <code>curl_cffi</code> con fingerprint Chrome.</li>
  <li>Se <code>USO_COOKIE_MANUALE = Si</code>: avvia Playwright headless per accettare il banner e inietta <code>MANUAL_IOLCMP_VALUE</code> come <code>iolcmp-exp</code>.<br>
      Se <code>USO_COOKIE_MANUALE = No</code>: nessun Playwright, nessun cookie manuale, flusso HTTP puro.</li>
  <li>Pre-validazione reCAPTCHA v3 → se il server richiede il v2, lo risolve con 2Captcha.</li>
  <li>Check username opzionale (con <code>check_username.php</code> per Libero/Virgilio).</li>
  <li>Esegue le chiamate API specifiche per il provider scelto (Libero/Virgilio/Tiscali).</li>
  <li>Richiede il numero a OnlineSim (o fallback), invia le challenge, attende l'SMS, verifica il PIN.</li>
  <li><strong>Salva i cookie di sessione + proxy in <code>cookies/USERNAME.json</code></strong> (Rev 5).</li>
  <li>Sposta gli account creati in <code>account_creati.txt</code>.</li>
</ol>

<h3><code>processa_account_creati.py</code> (Rev 5)</h3>
<ol>
  <li>Legge gli account da <code>account_creati.txt</code> (formato <code>DATA | PROVIDER | USERNAME | PASSWORD | ...</code>).</li>
  <li>Per ogni account, apre CloakBrowser su <code>https://login.libero.it/</code>.</li>
  <li>Accetta il banner cookie (iubenda) se presente.</li>
  <li>Inserisce username e password, clicca "Avanti".</li>
  <li>Attende il caricamento della pagina mail (<code>mail1.libero.it/appsuite/</code>).</li>
  <li>Gestisce i pulsanti <strong>Annulla/Fine</strong> (cercandoli in tutti i frame, iframe inclusi).</li>
  <li>Attende un tempo casuale (1–8s) prima di chiudere.</li>
  <li>Pausa tra un account e il successivo (3–8s).</li>
</ol>

<h2 id="file">🧩 File del progetto</h2>
<table>
  <thead>
    <tr><th>File/Cartella</th><th>Descrizione</th></tr>
  </thead>
  <tbody>
    <tr><td><code>Libero-Virglio-Tiscali-Creazione Automatizzata v1.1._rev5.py</code></td><td><span class="badge badge-new">NUOVO</span> Script unificato Rev 5 con salvataggio cookie+proxy (Libero/Virgilio/Tiscali)</td></tr>
    <tr><td><code>processa_account_creati.py</code></td><td><span class="badge badge-new">NUOVO</span> Login/attivazione account creati con CloakBrowser</td></tr>
    <tr><td><code>Libero-Virglio-Tiscali-Creazione Automatizzata v1.1._rev4.py</code></td><td>Script unificato Rev 4 con flag <code>USO_COOKIE_MANUALE</code></td></tr>
    <tr><td><code>v1.1_rev3_bonus/</code></td><td>Cartella con script Rev 3 Bonus (supporto Tiscali, senza flag cookie)</td></tr>
    <tr><td><code>Libero-Virglio Creazione Automatizzata v1.1._rev3.py</code></td><td>Script v1.1 Rev 3 (Libero/Virgilio - Cookie Manuale)</td></tr>
    <tr><td><code>Libero-Virglio Creazione Automatizzata v1.1._rev2.py</code></td><td>Script v1.1 Rev 2 (Cookie Auto via Playwright)</td></tr>
    <tr><td><code>Libero-Virglio Creazione Automatizzata v1.0.py</code></td><td>Script legacy v1.0 (solo browser)</td></tr>
    <tr><td><code>Login con cookie json per accesso istantaneo.py</code></td><td>Login rapido con i cookie salvati</td></tr>
    <tr><td><code>Estensione Browser Cookie Extractor</code></td><td>Estensione per estrarre <code>iolcmp-exp</code> facilmente</td></tr>
    <tr><td><code>config.txt</code></td><td>Configurazione (creato/aggiornato al primo avvio)</td></tr>
    <tr><td><code>config.example.txt</code></td><td>Esempio di configurazione</td></tr>
    <tr><td><code>dati_account.txt</code></td><td>Account da creare (creato al primo avvio)</td></tr>
    <tr><td><code>dati_account.example.txt</code></td><td>Esempio formato account</td></tr>
    <tr><td><code>account_creati.txt</code></td><td>Account creati con successo (creato al primo avvio)</td></tr>
    <tr><td><code>com_prov.json</code></td><td>Lista comuni/province per <code>R</code></td></tr>
    <tr><td><code>password_vietati.txt</code></td><td>Password comuni scartate dal sito</td></tr>
    <tr><td><code>cookies/</code></td><td>Cookie di sessione salvati + proxy (creato al primo avvio)</td></tr>
  </tbody>
</table>

<h2 id="faq">❓ FAQ</h2>

<div class="faq-item">
  <strong>Q: Devo pagare qualcosa?</strong>
  <p>Lo script è MIT e gratuito. OnlineSim e Webshare sono a pagamento. CloakBrowser ha una build gratuita (v146 senza chiave, o free tier con login GitHub limitato a 1 sessione) e tier Pro opzionali. 2Captcha è a pagamento (necessario solo per <code>curl</code> o per il captcha automatico in browser).</p>
</div>

<div class="faq-item">
  <strong>Q: Ho il CAPTCHA in <code>browser</code>.</strong>
  <p>Con <code>Risolvi captcha con 2captcha (browser) = Si</code> e <code>2CAPTCHA_API_KEY</code> valida, lo script lo risolve da solo. Con <code>No</code>, devi risolverlo tu manualmente nella finestra del browser (come nella v1.0).</p>
</div>

<div class="faq-item">
  <strong>Q: Ho il CAPTCHA in <code>curl</code>.</strong>
  <p>In <code>curl</code> 2Captcha è obbligatorio: lo script risolve v3 (pre-validazione) e v2 (se richiesto) automaticamente. Senza <code>2CAPTCHA_API_KEY</code> la registrazione si blocca.</p>
</div>

<div class="faq-item">
  <strong>Q: Come ottengo il cookie <code>iolcmp-exp</code>?</strong>
  <p>Usa l'estensione browser inclusa nel repository. Visita libero.it o virgilio.it, accetta i cookie se richiesto, e clicca sull'icona dell'estensione per copiare il valore. Incollalo in <code>MANUAL_IOLCMP_VALUE</code> in <code>config.txt</code> (necessario solo con <code>USO_COOKIE_MANUALE = Si</code>).</p>
</div>

<div class="faq-item">
  <strong>Q: Posso fare a meno del cookie manuale?</strong>
  <p>Sì, dalla Rev 4: imposta <code>USO_COOKIE_MANUALE = No</code>. La registrazione via <code>curl</code> partirà senza Playwright e senza <code>iolcmp-exp</code>. Se il server rifiuta per consenso mancante, torna a <code>Si</code> e fornisci il cookie.</p>
</div>

<div class="faq-item">
  <strong>Q: Posso usare le versioni precedenti insieme alla Rev 5?</strong>
  <p>Sì. Stessa cartella, stesso <code>config.txt</code> (la Rev 5 aggiunge le chiavi nuove preservando le tue), stessi <code>dati_account.txt</code> e <code>account_creati.txt</code>. Avvia lo script che preferisci.</p>
</div>

<div class="faq-item">
  <strong>Q: La Rev 5 modifica i miei file?</strong>
  <p>Solo <code>config.txt</code>, e solo per aggiungere le chiavi nuove mancanti. I valori esistenti e le chiavi custom vengono preservati. <code>dati_account.txt</code> e <code>account_creati.txt</code> non vengono toccati se non per le righe degli account processati. I cookie vengono salvati in <code>cookies/USERNAME.json</code>.</p>
</div>

<div class="faq-item">
  <strong>Q: Quale metodo scelgo?</strong>
  <p><code>browser</code> è più semplice (nessuna chiave 2Captcha obbligatoria, CloakBrowser gestisce il fingerprint). <code>curl</code> è più veloce e leggero ma richiede 2Captcha e può essere bloccato più facilmente se il fingerprint non basta. Con <code>USO_COOKIE_MANUALE = No</code> il metodo <code>curl</code> è il più leggero in assoluto (nessun browser headless).</p>
</div>

<div class="faq-item">
  <strong>Q: Come registro su Tiscali?</strong>
  <p>Con la Rev 5 basta impostare <code>PROVIDER = "tiscali"</code> e <code>METODO = curl</code>. La gestione dei cookie Tiscali è automatica (Playwright headless) e indipendente da <code>USO_COOKIE_MANUALE</code>. Assicurati che il comune nel file accounts sia nel formato <code>Città (SIGLA)</code> o direttamente la sigla.</p>
</div>

<div class="faq-item">
  <strong>Q: A cosa serve <code>processa_account_creati.py</code>?</strong>
  <p>Serve per <strong>attivare</strong> gli account appena creati: esegue il login su <code>login.libero.it</code> (o Virgilio) con CloakBrowser, visita la pagina mail e gestisce i banner post-login (Annulla/Fine). È utile per verificare che le credenziali funzionino e per "scaldare" l'account.</p>
</div>

<div class="faq-item">
  <strong>Q: Perché salvare i cookie insieme al proxy?</strong>
  <p>Perché il proxy è parte integrante della sessione. Salvando cookie + proxy in <code>cookies/USERNAME.json</code>, una visita successiva può riutilizzare la stessa sessione <strong>senza perdere il proxy</strong>, mantenendo l'autenticazione e evitando di rifare il login da zero.</p>
</div>

<div class="faq-item">
  <strong>Q: <code>processa_account_creati.py</code> richiede 2Captcha?</strong>
  <p>No, di norma no: il login su <code>login.libero.it</code> non presenta captcha. Se dovesse comparire, lo script non lo gestisce automaticamente (a differenza della creazione). In caso di captcha, risolvilo manualmente nella finestra del browser.</p>
</div>

<h2 id="licenza">📄 Licenza</h2>
<p>Codice del progetto: MIT — vedi <code>LICENSE</code>. Binario CloakBrowser: licenza proprietaria CloakHQ — vedi <code>BINARY-LICENSE.md</code>.</p>

<div class="footer">
  <p>README aggiornato per la versione <strong>v1.1 Rev 5</strong>. Ultimo aggiornamento: 2026.</p>
</div>

</div>
</body>
</html>