# NexStudio 2.0: tuşlar nex.send_hotkey ile gönderilir (güvenilir SendInput / USB HID).
# 2.8.3: Discord'un Ctrl+Shift+M/D kısayolları yalnızca Discord penceresi öndeyken çalışıyordu. Artık Discord'un
# "Tuş Atamaları"na bir kez tanımlanan global kısayollar gönderilir (Discord arka plandayken ve oyundayken de çalışır):
#   Sustur = Ctrl+Shift+F13, Sağırlaş = Ctrl+Shift+F14   (F13–F24 hiçbir programla çakışmaz)
MUTE_KEY, DEAFEN_KEY = "ctrl+shift+f13", "ctrl+shift+f14"
SETUP_TEXT = (
    "Discord'u oyundayken de susturmak için bir kez şu ayarı yap:\n\n"
    "1. Discord > Kullanıcı Ayarları (⚙) > Tuş Atamaları > Tuş Ataması Ekle\n"
    "2. Eylem: 'Sesi Kapat/Aç'. Tuş kutusuna tıkla, sonra NexDeck'teki 'Sustur / Aç' tuşuna bas.\n"
    "3. Bir tuş ataması daha ekle: 'Sağırlaştır'. Aynı şekilde 'Sağırlaş / Aç' tuşuna bas.\n\n"
    "Discord kısayolları Ctrl+Shift+F13 ve Ctrl+Shift+F14 olarak görür. Bu kadar!")
PLUGIN_NAME = "Discord Kontrolleri"

ACTIONS = {
    "Discord kurulumu (bir kez)": {"type": "plugin", "plugin_name": PLUGIN_NAME, "function": "setup"},
    "Sustur / Aç (Mute)": {"type": "plugin", "plugin_name": PLUGIN_NAME, "function": "mute"},
    "Sağırlaş / Aç (Deafen)": {"type": "plugin", "plugin_name": PLUGIN_NAME, "function": "deafen"},
    "Aramayı Yanıtla": {"type": "plugin", "plugin_name": PLUGIN_NAME, "function": "answer"},
    "Aramayı Reddet / Kapat": {"type": "plugin", "plugin_name": PLUGIN_NAME, "function": "decline"},
    "Discord'u Öne Getir": {"type": "plugin", "plugin_name": PLUGIN_NAME, "function": "focus"}
}

def execute(func):
    import ctypes, subprocess
    if func == "mute": nex.send_hotkey(MUTE_KEY)
    elif func == "deafen": nex.send_hotkey(DEAFEN_KEY)
    elif func == "setup":
        import threading
        threading.Thread(target=lambda: ctypes.windll.user32.MessageBoxW(None, SETUP_TEXT, "NexStudio · Discord kurulumu", 0x40 | 0x40000), daemon=True).start()
    elif func == "answer": nex.send_hotkey("ctrl+enter")
    elif func == "decline": nex.send_hotkey("esc")
    elif func == "focus":
        try:
            output = subprocess.check_output('tasklist /FI "IMAGENAME eq Discord.exe" /NH /FO CSV', shell=True).decode('utf-8', errors='ignore')
            pids = [int(line.split('","')[1].strip('"')) for line in output.split('\n') if 'Discord.exe' in line]
            if not pids: return
            def foreach_window(hwnd, lParam):
                pid = ctypes.c_ulong()
                ctypes.windll.user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
                if pid.value in pids and ctypes.windll.user32.IsWindowVisible(hwnd):
                    ctypes.windll.user32.SetForegroundWindow(hwnd)
                    return False
                return True
            ctypes.windll.user32.EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int))(foreach_window), 0)
        except: pass