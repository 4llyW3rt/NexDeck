"""
NexStudio: Kütüphanedeki TÜM görevlerin bilgisayar (local) ve telefon (web/PIN)
üzerinden POST /api2/assign ile atanabilirlik testi.

- Yalıtılmış çekirdek başlatır (NEXSTUDIO_PARENTAL_DRYRUN=1, auto_connect=false).
- Web sunucusu port 45729'u almasın diye başlangıçta 45729'u güvenli biçimde korur
  (gerçek uygulama 45729'daysa dokunmaz); yine de 45729 alınırsa hemen durdurur.
- Hiçbir görevi ÇALIŞTIRMAZ (/api2/test, /exec, /api2/volume, /api2/encoder yok).
- Her görev için:
    (1) Bilgisayardan POST /api2/assign (örnek arg ile)
    (2) Telefondan PIN oturumu ile /<kod>/api2/assign (arg BOŞKEN)
    (3) Telefondan PIN oturumu ile /<kod>/api2/assign (arg DOLUYKEN)
- Ek olarak, hazır kısayol tanımlı (needs=="hotkey", özel kategori dışı) görevlerin
  bilgisayardan arg boşken atandığında varsayılan kısayolunu koruyup korumadığını denetler.

Kullanım:
    python "C:/Users/alime/Desktop/NexHub Cop/agy_work/ui/assign_all_tasks_test.py"
"""

import http.cookiejar
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

# Kullanım: python tests/assign_all_tasks_test.py [src klasörü] [geçici veri klasörü]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SRC = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(REPO, "src")
DATA = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(os.environ.get("TEMP", HERE), "nexstudio_assign_test")

FORBIDDEN_LOCAL_PORTS = {56403, 55353}
REAL_WEB_PORT = 45729

SAMPLE_ARGS = {
    "web": "youtube.com",
    "app": "notepad.exe",
    "hotkey": "ctrl+shift+f20",
    "text": "merhaba",
}

# Telefondan bilerek yasak olan needs türleri (app_api._LOCAL_ONLY_TASK_TYPES:
# custom_app -> "app", custom_hotkey -> "hotkey", type_text -> "text")
EXPECTED_REMOTE_FORBIDDEN_NEEDS = {"app", "hotkey", "text"}

results = []


def check(name, cond, detail=""):
    ok = bool(cond)
    results.append((ok, name, detail))
    if ok:
        print(f"PASS {name}")
    else:
        suffix = f" -- {detail}" if detail else ""
        print(f"FAIL {name}{suffix}")


def make_local_client(port, token):
    def call(method, ep, body=None):
        url = f"http://127.0.0.1:{port}/api2/{ep}"
        data = None if body is None else json.dumps(body).encode("utf-8")
        headers = {"X-Nex-Token": token}
        if data is not None:
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                raw = resp.read().decode("utf-8", "replace")
                return resp.status, json.loads(raw or "{}")
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", "replace")
            try:
                payload = json.loads(raw or "{}")
            except Exception:
                payload = {"raw": raw}
            return e.code, payload

    return call


class PhoneClient:
    def __init__(self, base_url, ua):
        self.base = base_url.rstrip("/")
        self.ua = ua
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def get(self, path=""):
        req = urllib.request.Request(self.base + path, headers={"User-Agent": self.ua})
        try:
            with self.opener.open(req, timeout=15) as r:
                return r.status, r.geturl(), r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, self.base + path, e.read().decode("utf-8", "replace")

    def post(self, ep, body):
        req = urllib.request.Request(
            f"{self.base}/api2/{ep}",
            data=json.dumps(body).encode("utf-8"),
            headers={"User-Agent": self.ua, "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with self.opener.open(req, timeout=15) as r:
                raw = r.read().decode("utf-8", "replace")
                return r.status, json.loads(raw or "{}")
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", "replace")
            try:
                payload = json.loads(raw or "{}")
            except Exception:
                payload = {"raw": raw}
            return e.code, payload

    def cookies(self):
        return {c.name for c in self.jar}


def start_web_safely(local_call):
    """Web sunucusunu 45729 dışındaki bir portta başlatır."""
    guard = None
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            s.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        try:
            s.bind(("0.0.0.0", REAL_WEB_PORT))
            s.listen(1)
            guard = s
        except OSError:
            # 45729 zaten kullanımda (ör. gerçek uygulama); dokunmadan kapat.
            s.close()

        st, web = local_call("POST", "web", {"op": "start"})
        if st != 200 or not web.get("running") or not web.get("url"):
            return st, web, None

        parsed = urllib.parse.urlparse(web["url"])
        port = parsed.port
        if port == REAL_WEB_PORT:
            # Güvenlik: 45729 alındıysa hemen durdur.
            local_call("POST", "web", {"op": "stop"})
            return st, web, REAL_WEB_PORT

        return st, web, port
    finally:
        if guard is not None:
            try:
                guard.close()
            except Exception:
                pass


def main():
    os.makedirs(DATA, exist_ok=True)
    rt_path = os.path.join(DATA, "runtime.json")
    try:
        os.remove(rt_path)
    except FileNotFoundError:
        pass

    with open(os.path.join(DATA, "config.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "auto_connect": False,
                "welcome_done": True,
                "web_access_mode": "pin",
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    env = dict(
        os.environ,
        NEXSTUDIO_DATA_DIR=DATA,
        QT_QPA_PLATFORM="offscreen",
        PYTHONIOENCODING="utf-8",
        NEXSTUDIO_PARENTAL_DRYRUN="1",
    )

    core = subprocess.Popen(
        [sys.executable, os.path.join(SRC, "nexstudio_ui.py")],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    local_call = None
    web_started = False

    unexpected_rejections = []
    forbidden_rejected = []
    preset_hotkey_wiped = []

    try:
        for _ in range(60):
            if os.path.exists(rt_path):
                break
            time.sleep(0.5)

        check("yalıtılmış çekirdek runtime.json oluşturdu", os.path.exists(rt_path))
        if not os.path.exists(rt_path):
            return 1

        with open(rt_path, "r", encoding="utf-8") as f:
            rt = json.load(f)

        local_port = rt["port"]
        local_token = rt["token"]
        check(
            "yerel API portu gerçek uygulamanın portu değil",
            local_port not in FORBIDDEN_LOCAL_PORTS,
            f"port={local_port}",
        )
        local_call = make_local_client(local_port, local_token)

        st, state_data = local_call("GET", "state")
        check("GET /api2/state 200 döner", st == 200 and state_data.get("ok") is True, f"status={st}")
        library = state_data.get("library") or []
        all_tasks = []
        for grp in library:
            cat = grp["cat"]
            for it in grp["items"]:
                all_tasks.append((cat, it["name"], it.get("needs", "")))

        check("kütüphane boş değil", len(all_tasks) > 0, f"count={len(all_tasks)}")
        print(f"INFO: Toplam {len(all_tasks)} görev, {len(library)} kategori bulundu.")

        # Web sunucusunu 45729 dışındaki bir portta başlat
        st_w, web, web_port = start_web_safely(local_call)
        web_started = bool(web and web.get("running") and web_port != REAL_WEB_PORT)
        check(
            "web sunucusu 45729 dışında bir portta başladı",
            st_w == 200 and web_started and web_port is not None and web_port != REAL_WEB_PORT,
            f"status={st_w}, url={web.get('url') if isinstance(web, dict) else web}, port={web_port}",
        )
        if not web_started:
            return 1

        parsed_web = urllib.parse.urlparse(web["url"])
        base_url = f"http://127.0.0.1:{parsed_web.port}{parsed_web.path}"
        pin = web["pin"]
        print(f"INFO: Yerel API 127.0.0.1:{local_port}, Web sunucusu 127.0.0.1:{parsed_web.port}")

        phone = PhoneClient(base_url, "Mozilla/5.0 (Linux; Android 14; Pixel 8) Chrome/124 Mobile")
        st_login, _u, body_login = phone.get(f"?pin={pin}")
        check(
            "telefon PIN ile oturum açtı",
            st_login == 200 and "NEX_BOOT" in body_login and "nexstudio_sess" in phone.cookies(),
            f"status={st_login}, cookies={phone.cookies()}",
        )

        # Her görevi test et (ASLA /api2/test çağırma!)
        for cat, name, needs in all_tasks:
            sample_arg = SAMPLE_ARGS.get(needs, "")
            label = f"[{cat}] {name} (needs={needs!r})"

            # (1) Bilgisayardan POST /api2/assign (uygun örnek arg ile)
            payload_local = {"sig": "BTN:1", "cat": cat, "act": name}
            if sample_arg:
                payload_local["arg"] = sample_arg
            st_loc, d_loc = local_call("POST", "assign", payload_local)
            ok_loc = st_loc == 200 and d_loc.get("ok") is True
            check(f"desktop assign: {label}", ok_loc, f"status={st_loc}, resp={d_loc}")
            if not ok_loc:
                unexpected_rejections.append({
                    "where": "desktop",
                    "cat": cat,
                    "name": name,
                    "needs": needs,
                    "status": st_loc,
                    "error": d_loc.get("error", str(d_loc)),
                })

            # Ek teşhis: hazır kısayol görevleri (özel kategori dışındaki needs=='hotkey')
            # bilgisayardan boş arg (sürükle-bırak akışı) ile atanınca kısayolu siliniyor mu?
            if needs == "hotkey" and "Özel" not in cat and "Custom" not in cat:
                st_emp, d_emp = local_call("POST", "assign", {"sig": "BTN:1", "cat": cat, "act": name})
                if st_emp == 200 and d_emp.get("ok"):
                    _, st_after = local_call("GET", "state")
                    saved_btn = (st_after.get("buttons") or {}).get("BTN:1") or {}
                    if not saved_btn.get("arg"):
                        preset_hotkey_wiped.append({
                            "cat": cat,
                            "name": name,
                            "saved_arg": saved_btn.get("arg", ""),
                            "details": saved_btn.get("details", ""),
                        })

            # (2a) Telefondan ARG BOŞKEN /<kod>/api2/assign
            st_p_empty, d_p_empty = phone.post("assign", {"sig": "BTN:1", "cat": cat, "act": name, "arg": ""})

            # (2b) Telefondan ARG DOLUYKEN /<kod>/api2/assign
            payload_p_filled = {"sig": "BTN:1", "cat": cat, "act": name}
            if sample_arg:
                payload_p_filled["arg"] = sample_arg
            st_p_filled, d_p_filled = phone.post("assign", payload_p_filled)

            is_forbidden = needs in EXPECTED_REMOTE_FORBIDDEN_NEEDS

            if is_forbidden:
                ok_empty = st_p_empty in (400, 403) and d_p_empty.get("ok") is False
                ok_filled = st_p_filled in (400, 403) and d_p_filled.get("ok") is False
                check(
                    f"phone forbidden (empty arg): {label}",
                    ok_empty,
                    f"status={st_p_empty}, resp={d_p_empty}",
                )
                check(
                    f"phone forbidden (filled arg): {label}",
                    ok_filled,
                    f"status={st_p_filled}, resp={d_p_filled}",
                )
                forbidden_rejected.append({
                    "cat": cat,
                    "name": name,
                    "needs": needs,
                    "empty_status": st_p_empty,
                    "empty_error": d_p_empty.get("error", ""),
                    "filled_status": st_p_filled,
                    "filled_error": d_p_filled.get("error", ""),
                })
            else:
                ok_empty = st_p_empty == 200 and d_p_empty.get("ok") is True
                ok_filled = st_p_filled == 200 and d_p_filled.get("ok") is True
                check(
                    f"phone assign (empty arg): {label}",
                    ok_empty,
                    f"status={st_p_empty}, resp={d_p_empty}",
                )
                if not ok_empty:
                    unexpected_rejections.append({
                        "where": "phone_empty_arg",
                        "cat": cat,
                        "name": name,
                        "needs": needs,
                        "status": st_p_empty,
                        "error": d_p_empty.get("error", str(d_p_empty)),
                    })
                check(
                    f"phone assign (filled arg): {label}",
                    ok_filled,
                    f"status={st_p_filled}, resp={d_p_filled}",
                )
                if not ok_filled:
                    unexpected_rejections.append({
                        "where": "phone_filled_arg",
                        "cat": cat,
                        "name": name,
                        "needs": needs,
                        "status": st_p_filled,
                        "error": d_p_filled.get("error", str(d_p_filled)),
                    })

        # Temizlik: BTN:1'i boşalt
        st_clr, d_clr = local_call("POST", "clear", {"sig": "BTN:1"})
        check("BTN:1 temizlendi", st_clr == 200 and d_clr.get("ok") is True, f"status={st_clr}")

        print("\n=== OZET: BEKLENMEYEN REDLER ===")
        if not unexpected_rejections:
            print("(Yok)")
        else:
            for item in unexpected_rejections:
                print(
                    f"- [{item['where']}] kategori={item['cat']!r} | ad={item['name']!r} | "
                    f"needs={item['needs']!r} | HTTP {item['status']} | hata={item['error']!r}"
                )

        print("\n=== OZET: TELEFONDAN YASAKLI SINIFTA REDDEDILENLER (needs in app/hotkey/text) ===")
        for item in forbidden_rejected:
            print(
                f"- kategori={item['cat']!r} | ad={item['name']!r} | needs={item['needs']!r} | "
                f"empty=HTTP {item['empty_status']} ({item['empty_error']!r}) | "
                f"filled=HTTP {item['filled_status']} ({item['filled_error']!r})"
            )

        print("\n=== EK TESHIS: MASAUSTUNDEN BOS ARG ILE ATANINCA KISAYOLU SILINEN HAZIR GOREVLER ===")
        if not preset_hotkey_wiped:
            print("(Yok)")
        else:
            for item in preset_hotkey_wiped:
                print(
                    f"- kategori={item['cat']!r} | ad={item['name']!r} | "
                    f"kayitli_arg={item['saved_arg']!r} | details={item['details']!r}"
                )

    finally:
        if local_call is not None and web_started:
            try:
                local_call("POST", "web", {"op": "stop"})
            except Exception:
                pass
        try:
            core.kill()
            core.wait(timeout=5)
        except Exception:
            pass

    passed = sum(1 for ok, _, _ in results if ok)
    total = len(results)
    print(f"\n{passed}/{total} geçti")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
