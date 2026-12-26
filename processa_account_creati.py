import json
import os
import random
import re
import time
import logging
from datetime import datetime
from pathlib import Path

from colorama import init as colorama_init, Fore, Style

try:
    import cloakbrowser
    CLOAKBROWSER_AVAILABLE = True
except ImportError:
    cloakbrowser = None
    CLOAKBROWSER_AVAILABLE = False

colorama_init(autoreset=True)

SCRIPT_DIR      = Path(__file__).resolve().parent
CREATED_FILE    = SCRIPT_DIR / "account_creati.txt"
LOGIN_URL       = "https://login.libero.it/"
MAIL_URL        = "https://mail1.libero.it/appsuite/#!!&app=io.ox/portal"

# ============================================================
# LOGGING COLORATO
# ============================================================
class ColorFormatter(logging.Formatter):
    COLORS = {
        logging.DEBUG:    Fore.CYAN,
        logging.INFO:     Fore.WHITE,
        logging.WARNING:  Fore.YELLOW + Style.BRIGHT,
        logging.ERROR:    Fore.RED + Style.BRIGHT,
        logging.CRITICAL: Fore.RED + Style.BRIGHT + Style.BRIGHT,
    }
    def format(self, record):
        c = self.COLORS.get(record.levelno, Fore.WHITE)
        return f"{c}{super().format(record)}{Style.RESET_ALL}"

_handler = logging.StreamHandler()
_handler.setFormatter(ColorFormatter("%(asctime)s %(levelname)s %(message)s"))
logging.basicConfig(level=logging.INFO, handlers=[_handler])

RESET = Style.RESET_ALL

def log(msg):
    ts = f"{datetime.now():%H:%M:%S}"
    if msg.startswith("[***]"):
        color = Fore.GREEN + Style.BRIGHT
    elif msg.startswith("[+]"):
        color = Fore.GREEN
    elif msg.startswith("[i]"):
        color = Fore.CYAN
    elif msg.startswith("[!]"):
        color = Fore.YELLOW + Style.BRIGHT
    elif msg.startswith("[-]"):
        color = Fore.RED + Style.BRIGHT
    elif msg.startswith("###"):
        color = Fore.WHITE + Style.BRIGHT
    else:
        color = Fore.WHITE
    print(f"{Fore.BLACK + Style.BRIGHT}[{ts}]{RESET} {color}{msg}{RESET}")


# ============================================================
# PARSING account_creati.txt
# Formato: DATA | PROVIDER | USERNAME | PASSWORD | NOME COGNOME | DOB | GENDER | COMUNE
# ============================================================
def load_created_accounts():
    accounts = []
    if not CREATED_FILE.exists():
        log(f"[-] File {CREATED_FILE.name} non trovato.")
        return accounts

    for idx, raw in enumerate(CREATED_FILE.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4:
            log(f"[!] Riga {idx} non valida (attesi almeno 4 campi): {line[:80]}")
            continue

        provider = parts[1].lower().strip()
        username = parts[2].strip()
        password = parts[3].strip()

        if not username or not password:
            log(f"[!] Riga {idx} senza username/password: salto")
            continue

        if "@" in username:
            email = username
        else:
            domain = {
                "libero": "libero.it",
                "virgilio": "virgilio.it",
                "tiscali": "tiscali.it",
            }.get(provider, "libero.it")
            email = f"{username}@{domain}"

        accounts.append({
            "line": raw,
            "provider": provider,
            "username": username,
            "email": email,
            "password": password,
        })

    return accounts


def accept_cookies(page, timeout_ms=8000):
    selectors = [
        "button.iubenda-cs-accept-btn",
        "button.ubl-cst__btn--accept",
        "text=Accetta e Chiudi",
        "text=Accetta tutto",
        "text=Accetta",
    ]
    for sel in selectors:
        try:
            btn = page.wait_for_selector(sel, timeout=timeout_ms, state="visible")
            if btn:
                btn.click()
                log(f"[+] Banner cookie accettato ({sel})")
                # Attende che il banner sparisca
                try:
                    page.wait_for_selector("button.iubenda-cs-accept-btn",
                                           state="detached", timeout=5000)
                except Exception:
                    pass
                return True
        except Exception:
            continue
    log("[i] Nessun banner cookie visibile.")
    return False


def force_fill(page, selector, value, timeout=8000):
    try:
        page.wait_for_selector(selector, timeout=timeout, state="visible")
    except Exception:
        log(f"[!] Campo non trovato: {selector}")
        return False

    try:
        page.evaluate(
            "(sel) => { const el=document.querySelector(sel); if(el) el.removeAttribute('readonly'); }",
            selector,
        )
    except Exception:
        pass

    try:
        page.fill(selector, value, timeout=timeout)
    except Exception:
        try:
            page.fill(selector, value, force=True, timeout=timeout)
        except Exception:
            page.evaluate(
                """([sel,v]) => {
                    const el = document.querySelector(sel);
                    if (!el) return;
                    el.removeAttribute('readonly');
                    el.value = v;
                    el.dispatchEvent(new Event('input', {bubbles:true}));
                    el.dispatchEvent(new Event('change', {bubbles:true}));
                    el.dispatchEvent(new Event('keyup', {bubbles:true}));
                }""",
                [selector, value],
            )

    for ev in ("input", "change", "keyup"):
        try:
            page.dispatch_event(selector, ev)
        except Exception:
            pass

    return True


def click_avanti(page, timeout=15000):
    selectors = [
        "#form_submit",
        "button#form_submit",
        "button.iol-material-button-contained",
        "text=Avanti",
    ]
    for sel in selectors:
        try:
            btn = page.wait_for_selector(sel, timeout=timeout, state="visible")
            if btn:
                btn.click()
                log(f"[+] Cliccato Avanti ({sel})")
                return True
        except Exception:
            continue
    log("[-] Pulsante Avanti non trovato.")
    return False


def handle_post_login_banners(page, timeout=25000):
    clicked_any = False
    deadline = time.time() + (timeout / 1000.0)

    close_selectors = [
        "button[data-action='close']",
        "button.btn-default[aria-label='Close']",
        "button.btn-default",
    ]
    done_selectors = [
        "button[data-action='done']",
        "button.btn-primary",
    ]

    def _find_and_click(selectors, label):
        for frame in page.frames:
            for sel in selectors:
                try:
                    el = frame.query_selector(sel)
                    if el and el.is_visible():
                        txt = (el.inner_text() or "").strip().lower()
                        if label == "annulla" and "annulla" not in txt and "close" not in (el.get_attribute("aria-label") or "").lower():
                            continue
                        if label == "fine" and "fine" not in txt:
                            continue
                        el.click()
                        log(f"[+] Cliccato {label} (frame: {frame.url[:60]}..., sel: {sel})")
                        return True
                except Exception:
                    continue
        return False

    while time.time() < deadline:
        if not clicked_any or True:
            if _find_and_click(close_selectors, "annulla"):
                clicked_any = True
                time.sleep(1.0)
                if _find_and_click(done_selectors, "fine"):
                    time.sleep(0.5)
                    return True
                continue

        if _find_and_click(done_selectors, "fine"):
            clicked_any = True
            time.sleep(0.5)
            return True

        time.sleep(0.8)

    if not clicked_any:
        log("[i] Nessun pulsante Annulla/Fine trovato in nessun frame: account considerato processato.")
    return clicked_any


def login_account(account, headless=False):
    email = account["email"]
    password = account["password"]
    provider = account["provider"]

    log("=" * 60)
    log(f"[i] Login provider={provider} | email={email}")
    log("=" * 60)

    if not CLOAKBROWSER_AVAILABLE:
        log("[-] cloakbrowser non installato. Installa con: pip install cloakbrowser")
        return False

    launch_kwargs = {
        "headless": headless,
        "humanize": True,
        "human_preset": "careful",
        "args": ["--fingerprint-allow-3p-cookies"],
    }

    browser = None
    try:
        browser = cloakbrowser.launch(**launch_kwargs)
        context = browser.new_context(
            locale="it-IT",
            viewport={"width": 1600, "height": 800},
        )
        page = context.new_page()

        log(f"[i] Apro {LOGIN_URL}")
        page.goto(LOGIN_URL, wait_until="domcontentloaded", timeout=60000)

        accept_cookies(page)

        log(f"[i] Inserisco username: {email}")
        if not force_fill(page, "#loginid", email):
            log("[-] Impossibile inserire username.")
            return False

        if not click_avanti(page):
            log("[-] Impossibile cliccare Avanti (username).")
            return False

        log("[i] Attendo campo password...")
        try:
            page.wait_for_selector("#password", timeout=20000, state="visible")
        except Exception:
            log("[-] Campo password non apparso.")
            return False

        log("[i] Inserisco password...")
        if not force_fill(page, "#password", password):
            log("[-] Impossibile inserire password.")
            return False

        if not click_avanti(page):
            log("[-] Impossibile cliccare Avanti (password).")
            return False

        log(f"[i] Attendo caricamento pagina mail (max 20s)...")
        try:
            page.wait_for_url("**mail1.libero.it/appsuite/**", timeout=20000)
            log(f"[+] Pagina mail raggiunta: {page.url}")
        except Exception:
            log(f"[i] URL dopo attesa: {page.url}")

        handle_post_login_banners(page, timeout=20000)

        wait_time = random.uniform(1, 8)
        log(f"[i] Attendo {wait_time:.1f}s prima di chiudere...")
        time.sleep(wait_time)

        log("[***] LOGIN COMPLETATO [***]")
        return True

    except Exception as e:
        log(f"[-] Eccezione durante login {email}: {e}")
        return False
    finally:
        if browser:
            try:
                browser.close()
            except Exception:
                pass

def main():
    log("[i] Avvio script login Libero/Virgilio con cloakbrowser")

    accounts = load_created_accounts()
    if not accounts:
        log("[-] Nessun account trovato in account_creati.txt.")
        return

    log(f"[i] Trovati {len(accounts)} account da processare.")

    ok_count = 0
    fail_count = 0

    for i, acc in enumerate(accounts, 1):
        log(f"\n### ACCOUNT {i}/{len(accounts)} — {acc['email']} ###")
        ok = login_account(acc, headless=False)
        if ok:
            ok_count += 1
            log(f"[+] Account {acc['email']} loggato con successo.")
        else:
            fail_count += 1
            log(f"[-] Account {acc['email']} FALLITO.")

        # Pausa tra un account e il successivo (3-8 secondi)
        if i < len(accounts):
            pause = random.uniform(3, 8)
            log(f"[i] Pausa {pause:.1f}s prima del prossimo account...")
            time.sleep(pause)

    log("\n" + "=" * 60)
    log(f"[i] COMPLETATO: {ok_count} successi, {fail_count} fallimenti")
    log("=" * 60)


if __name__ == "__main__":
    main()