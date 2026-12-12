import asyncio
import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from playwright.async_api import async_playwright


def seleziona_file_cookie() -> str | None:
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    percorso = filedialog.askopenfilename(
        title="Seleziona il file dei cookie",
        initialdir=os.getcwd(),
        filetypes=[
            ("File JSON cookie", "*.json"),
            ("Tutti i file", "*.*"),
        ],
    )

    root.destroy()
    return percorso or None


def chiedi_url_login_manuale() -> str:
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    from tkinter import simpledialog
    url = simpledialog.askstring(
        "Login manuale",
        "Inserisci l'URL della webmail per il login manuale\n"
        "(es. https://mail1.virgilio.it):",
        initialvalue="https://mail1.virgilio.it",
        parent=root,
    )
    root.destroy()

    if not url:
        url = "https://mail1.virgilio.it"
    if not url.startswith("http"):
        url = "https://" + url
    return url


def rileva_target_da_cookie(auth_file: str) -> str:
    with open(auth_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    cookies = data.get("cookies", [])
    if not cookies:
        raise ValueError(f"Nessun cookie trovato in '{auth_file}'.")

    for c in cookies:
        domain = (c.get("domain") or "").lstrip(".").lower()
        if domain.startswith("mail1.") or domain.startswith("mail."):
            return f"https://{domain}"

    for origin in data.get("origins", []):
        url = (origin.get("origin") or "").strip()
        if url:
            host = url.split("://", 1)[-1].split("/", 1)[0].lower()
            if host.startswith("mail1.") or host.startswith("mail."):
                return url

    escludi = (
        "google.com", "doubleclick.net", "bing.com", "clarity.ms",
        "criteo.com", "rubiconproject.com", "mgid.com", "insurads.com",
        "id5-sync.com", "nexx360.io", "imrworldwide.com", "prmutv.co",
        "wt-eu02.net", "evnt.iol.it", "iolam.it",
    )

    conteggio = {}
    for c in cookies:
        domain = (c.get("domain") or "").lstrip(".").lower()
        if not domain:
            continue
        if any(domain == e or domain.endswith("." + e) for e in escludi):
            continue
        conteggio[domain] = conteggio.get(domain, 0) + 1

    if not conteggio:
        raise ValueError(
            f"Impossibile dedurre un URL target dai cookie in '{auth_file}'."
        )

    dominio_top = max(conteggio, key=conteggio.get)
    return f"https://{dominio_top}"


def leggi_proxy_da_cookie(auth_file: str):
    try:
        with open(auth_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        return None

    proxy = data.get("proxy")
    if not proxy or not proxy.get("host"):
        return None

    if proxy.get("port"):
        server = f"http://{proxy['host']}:{proxy['port']}"
    else:
        server = f"http://{proxy['host']}"

    out = {"server": server}
    if proxy.get("username"):
        out["username"] = proxy["username"]
    if proxy.get("password"):
        out["password"] = proxy["password"]
    return out


def _leggi_proxy_raw(auth_file: str):
    try:
        with open(auth_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("proxy")
    except Exception:
        return None


def _leggi_cookies_esistenti(auth_file: str):
    try:
        with open(auth_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("cookies", []) or []
    except Exception:
        return []


def _leggi_origins_esistenti(auth_file: str):
    try:
        with open(auth_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("origins", []) or []
    except Exception:
        return []


def _merge_cookies(vecchi, nuovi):
    key = lambda c: (
        (c.get("name") or "").lower(),
        (c.get("domain") or "").lstrip(".").lower(),
        c.get("path") or "/",
    )
    merged = {}
    for c in vecchi:
        merged[key(c)] = c
    for c in nuovi:
        merged[key(c)] = c
    return list(merged.values())


def _origin_da_url(url: str) -> str:
    try:
        parts = url.split("/", 3)
        if len(parts) >= 3:
            return "/".join(parts[:3])
    except Exception:
        pass
    return url


async def salva_stato_con_proxy(context, auth_file: str, merge: bool = True):
    proxy_raw = _leggi_proxy_raw(auth_file)

    # 1) Cookies dal context
    try:
        cookies = await context.cookies()
    except Exception as e:
        print(f"⚠️  Context non disponibile ({e}): file lasciato invariato.")
        return False

    if merge:
        cookies = _merge_cookies(_leggi_cookies_esistenti(auth_file), cookies)

    # 2) Origins / localStorage: cerca su TUTTE le pagine aperte
    origins = []
    for p in context.pages:
        try:
            if p.is_closed():
                continue
            url = p.url
            if not url or url.startswith("about:") or url.startswith("chrome"):
                continue
            try:
                ls = await p.evaluate(
                    """() => {
                        const items = [];
                        try {
                            for (let i = 0; i < localStorage.length; i++) {
                                const k = localStorage.key(i);
                                items.push({name: k, value: localStorage.getItem(k)});
                            }
                        } catch (e) {}
                        return items;
                    }"""
                )
            except Exception:
                ls = []
            origins.append({
                "origin": _origin_da_url(url),
                "localStorage": ls or [],
            })
        except Exception:
            continue

    # 2b) Se non ho trovato origins validi, NON azzero quelli del file
    if not origins:
        origins = _leggi_origins_esistenti(auth_file)
        if origins:
            print("ℹ️  Nessuna pagina valida: mantengo gli origins già salvati.")

    # 3) Scrittura atomica
    data = {"cookies": cookies, "origins": origins, "proxy": proxy_raw}
    tmp_file = auth_file + ".tmp"
    try:
        with open(tmp_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp_file, auth_file)
        return True
    except Exception as e:
        print(f"⚠️  Errore scrittura file cookie: {e}")
        try:
            if os.path.exists(tmp_file):
                os.remove(tmp_file)
        except Exception:
            pass
        return False


async def auto_save_loop(context, auth_file: str, interval_s: int = 5,
                         stop_event: asyncio.Event = None):
    while True:
        if stop_event is not None and stop_event.is_set():
            break
        try:
            await asyncio.sleep(interval_s)
        except asyncio.CancelledError:
            break
        if stop_event is not None and stop_event.is_set():
            break
        try:
            ok = await salva_stato_con_proxy(context, auth_file)
            if ok:
                print(f"💾 [auto-save] Stato aggiornato in {auth_file}")
        except Exception as e:
            print(f"⚠️  [auto-save] Errore: {e}")


async def login_manuale(auth_file: str, target_url: str, proxy_cfg=None):
    print("=" * 60)
    print(f"👉 Verrà aperto il browser su: {target_url}")
    if proxy_cfg:
        print(f"   🌐 Proxy: {proxy_cfg['server']}")
        if proxy_cfg.get("username"):
            print(f"   🔑 Auth: {proxy_cfg['username']}")
    else:
        print("   🌐 Connessione diretta (nessun proxy)")
    print("   Effettua il LOGIN MANUALE.")
    print("   Quando sei dentro la webmail, torna qui e premi INVIO.")
    print("=" * 60)

    async with async_playwright() as p:
        launch_kwargs = {"headless": False}
        if proxy_cfg:
            launch_kwargs["proxy"] = proxy_cfg
        browser = await p.chromium.launch(**launch_kwargs)
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto(target_url)

        loop = asyncio.get_event_loop()
        await loop.run_in_executor(
            None, input,
            "\n✅ Login completato? Premi INVIO per salvare lo stato... "
        )

        ok = await salva_stato_con_proxy(context, auth_file)
        if ok:
            print(f"💾 Stato salvato in: {auth_file}")
        else:
            print("⚠️  Salvataggio non riuscito.")
        await browser.close()


async def main():
    auth_file = seleziona_file_cookie()

    if not auth_file:
        print("❌ Nessun file selezionato. Uscita.")
        return

    print(f"✅ File cookie selezionato: {auth_file}")

    proxy_cfg = (
        leggi_proxy_da_cookie(auth_file)
        if os.path.exists(auth_file) and os.path.getsize(auth_file) > 0
        else None
    )
    if proxy_cfg:
        print(f"🌐 Proxy rilevato nel file cookie: {proxy_cfg['server']}")
        if proxy_cfg.get("username"):
            print(f"   🔑 Auth proxy: {proxy_cfg['username']}")
    else:
        print("🌐 Nessun proxy associato a questa sessione (connessione diretta).")

    if os.path.exists(auth_file) and os.path.getsize(auth_file) > 0:
        try:
            target_url = rileva_target_da_cookie(auth_file)
            print(f"🎯 URL target rilevato dai cookie: {target_url}")
        except Exception as e:
            print(f"⚠️  Impossibile dedurre l'URL dai cookie: {e}")
            target_url = chiedi_url_login_manuale()
    else:
        target_url = chiedi_url_login_manuale()
        await login_manuale(auth_file, target_url, proxy_cfg)
        return

    playwright = await async_playwright().start()
    launch_kwargs = {"headless": False}
    if proxy_cfg:
        launch_kwargs["proxy"] = proxy_cfg
    browser = await playwright.chromium.launch(**launch_kwargs)
    context = await browser.new_context(storage_state=auth_file)

    page = await context.new_page()

    # Salvataggio ad ogni navigazione, agganciato a TUTTE le pagine (anche nuove tab)
    nav_save_lock = asyncio.Lock()

    async def _save_on_nav():
        async with nav_save_lock:
            try:
                await salva_stato_con_proxy(context, auth_file)
            except Exception:
                pass

    def _attach_nav_listener(p):
        try:
            def _on_nav(frame):
                try:
                    if frame == p.main_frame:
                        asyncio.create_task(_save_on_nav())
                except Exception:
                    pass
            p.on("framenavigated", _on_nav)
        except Exception:
            pass

    _attach_nav_listener(page)
    # Nuove tab aperte dal sito (es. popup di login)
    context.on("page", lambda new_p: _attach_nav_listener(new_p))

    try:
        await page.goto(target_url)
    except Exception as e:
        print(f"⚠️  Errore apertura iniziale: {e}")

    print(f"✅ Browser aperto con sessione da: {auth_file}")
    print(f"🎯 URL: {target_url}")
    if proxy_cfg:
        print(f"🌐 Proxy in uso: {proxy_cfg['server']}")
    else:
        print("🌐 Connessione diretta (nessun proxy)")
    print("🔄 Naviga liberamente. I cookie vengono salvati ogni 5s e ad ogni navigazione.")
    print("   Chiudi il browser (o premi Ctrl+C qui) per salvare lo stato finale.")
    print("=" * 60)

    stop_event = asyncio.Event()
    auto_save_task = asyncio.create_task(
        auto_save_loop(context, auth_file, interval_s=5, stop_event=stop_event)
    )

    browser_closed = asyncio.Event()

    def _on_disconnected():
        browser_closed.set()

    browser.on("disconnected", _on_disconnected)

    try:
        # Loop basato SOLO sullo stato del browser intero.
        # Se l'utente chiude una tab (anche quella iniziale) lo script CONTINUA
        # finché non chiude il browser o preme Ctrl+C.
        while not browser_closed.is_set():
            await asyncio.sleep(1)
        print("\n⏹️  Browser chiuso dall'utente.")
    except KeyboardInterrupt:
        print("\n⏹️  Chiusura in corso...")
    finally:
        stop_event.set()
        try:
            await auto_save_task
        except Exception:
            pass

        # Salvataggio finale con retry: se il context è chiuso, NON cancella il file
        saved = False
        for attempt in range(3):
            try:
                ok = await salva_stato_con_proxy(context, auth_file)
                if ok:
                    print(f"💾 Stato finale salvato in: {auth_file}")
                    saved = True
                    break
            except Exception as e:
                print(f"⚠️  Salvataggio finale (tentativo {attempt+1}): {e}")
                await asyncio.sleep(0.5)
        if not saved:
            print("ℹ️  Salvataggio finale non eseguito: il file resta com'era (ultimo auto-save valido).")

        try:
            await browser.close()
        except Exception:
            pass
        try:
            await playwright.stop()
        except Exception:
            pass


if __name__ == "__main__":
    asyncio.run(main())