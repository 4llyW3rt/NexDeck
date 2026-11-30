# NexDeck & NexStudio

**NexDeck**, Arduino Pro Micro tabanlı, dokunmatik ekranlı (Nextion 3.5"), 5 mekanik tuşlu, tekerlekli ve buzzer'lı açık kaynak bir makro kontrol panelidir — Stream Deck benzeri, yerli ve uygun maliyetli bir alternatif.
**NexStudio** ise NexDeck'i yöneten Windows uygulamasıdır: tuşlara görev atarsın, profiller arasında geçersin, telefondan kontrol edersin.

![NexDeck](assets/main.jpg)

## Öne çıkanlar (2.7)

- **Stream Deck tarzı arayüz:** cihaz ekranda birebir çizili; görevleri tuşlara sürükleyip bırak.
- **Gerçek USB klavye modu:** NexDeck tuşları donanım klavyesi gibi basabilir; hile korumalı oyunlarda ve OBS'de güvenilir çalışır.
- **NexStudio Web:** aynı arayüz telefonda (aynı Wi-Fi, PIN korumalı). *Kontrol* modunda tuşa dokun, görev bilgisayarda çalışsın.
- **Profiller:** her profil kendi tuş atamalarını tutar; cihazdaki bir tuşla profil değiştir.
- **Kişiselleştirme:** tuşlara emoji ya da resim, açık/koyu tema, vurgu rengi, arka plan fotoğrafı, şeffaf paneller.
- **Canlı gösterim:** cihazdaki tuşa basınca ekranda yanıp söner, tekerleği çevirince ekrandaki tekerlek döner.
- **Eklentiler:** OBS, Spotify, Discord, Zoom, VS Code, Photoshop… ve kendi eklentini birkaç satırla yazabilirsin.
- **Kararlılık:** kopunca otomatik yeniden bağlanma, bozulmaya dayanıklı ayar dosyası, hata günlüğü.
- **Cihazın yok mu?** Web modunda telefonun sanal NexDeck olur. Cihazı [kendin yapınca](docs/DONANIM.md) tek tıkla cihazlı sürüme geç.
- **Diller:** Türkçe, English, Deutsch — yeni dil tek bir dosyayla eklenir.

## Sürüm geçmişi

| Sürüm | Tarih | Özet |
|---|---|---|
| [2.8.9](../../releases/tag/nexstudio-v2.8.9) | 01.12.2026 | Güvenlik sertleştirme (Aylin'in denetimi) |
| [2.8.8](../../releases/tag/nexstudio-v2.8.8) | 01.12.2026 | Ortak ağlarda telefon tanıma düzeltmesi |
| [2.8.7](../../releases/tag/nexstudio-v2.8.7) | 01.12.2026 | Görev atama düzeltmeleri (Özel Web Sitesi telefondan, Pencere Yönetimi kısayolları) |
| [2.8.6](../../releases/tag/nexstudio-v2.8.6) | 01.12.2026 | Kurulumda masaüstü kısayolu hatası (Erişim engellendi) düzeltildi |
| [2.8.5](../../releases/tag/nexstudio-v2.8.5) | 01.12.2026 | Masaüstünde Kontrol/Düzenle modu: tek tıkla çalıştırma |
| [2.8.4](../../releases/tag/nexstudio-v2.8.4) | 30.11.2026 | Denetimli, kutlamalı ilk kullanım rehberi |
| [2.8.3](../../releases/tag/nexstudio-v2.8.3) | 30.11.2026 | Discord sustur/sağırlaş arka planda ve oyunda da çalışır |
| [2.8.2](../../releases/tag/nexstudio-v2.8.2) | 30.11.2026 | Ebeveyn kontrolü düzeltmeleri, tekerlek kaldırma, web modunda ekstra sayfalar |
| [2.8.1](../../releases/tag/nexstudio-v2.8.1) | 27.11.2026 | Telegram ile ev dışından ek süre onayı, günlük rapor |
| [2.8](../../releases/tag/nexstudio-v2.8.0) | 27.11.2026 | Ebeveyn kontrolü: şifre, günlük süre ve saat sınırı, tam ekran kilit, ek süre |
| [2.7.3](../../releases/tag/nexstudio-v2.7.3) | 27.11.2026 | Telefonda tekerlek ekleme ve serbest ızgara, Antigravity (Gemini) testleriyle bulunan güvenlik açıkları kapatıldı |
| [2.7.2](../../releases/tag/nexstudio-v2.7.2) | 27.11.2026 | Telefondan kısayol/metin ataması kapatıldı, telefon sayfaları ve eklentiler çevrildi |
| [2.7.1](../../releases/tag/nexstudio-v2.7.1) | 27.11.2026 | Çoklu ajan testiyle bulunan 30+ hata: Düzen menüsü, ekstra tekerlek penceresi, web cihaz güvenliği, çeviriler |
| [2.7](../../releases/tag/nexstudio-v2.7.0) | 27.11.2026 | Ekstra ses tekerlekleri, web modunda serbest ızgara |
| [2.6.1 – 2.6.4](../../releases) | 27.11.2026 | Logo, odak modu, geliştirici modu, bağlanan cihazlar + engelleme + onay, otomatik güncelleme (UAC'siz kurulum) |
| [2.6](../../releases/tag/nexstudio-v2.6.0) | 27.11.2026 | Web modu (cihazsız kullanım), karşılama ekranı, dil paketleri (EN, DE), donanım rehberi |
| [2.5.1](../../releases/tag/nexstudio-v2.5.1) | 27.11.2026 | Kod modüllere bölündü, telefon bağlantısı (web portu) düzeltmesi |
| [2.5](../../releases/tag/nexstudio-v2.5.0) | 27.11.2026 | Yeni arayüz, NexStudio Web, döndürülebilir tekerlek, canlı gösterim |
| [2.0](../../releases/tag/nexstudio-v2.0.0) | 25.11.2026 | Kararlılık sürümü, firmware 2.0 (USB HID), otomatik yeniden bağlanma |
| [1.5](../../releases/tag/nexstudio-v1.5.0) | 18.06.2026 | Web Kontrolü güvenliği, tanınan cihazlar, sistem günlüğü |
| 1.x | 2026 | İlk NexDeck masaüstü uygulaması |

Tüm ayrıntılar ve her değişikliğin nedeni: [CHANGELOG.md](CHANGELOG.md)

## Depo yapısı

```
src/
├── nexstudio_ui.py        Giriş noktası
├── nexstudio/             Uygulama kodu: core, engine (görevler/eklentiler/profiller), serial_link,
│                          webserver (telefon), app_api (yeni arayüz API'si), classic_* (klasik görünüm)
├── web_ui/app.html        Yeni arayüz (masaüstü penceresi + NexStudio Web)
├── plugins/               Hazır eklentiler (ilk açılışta %APPDATA%\NexStudio\plugins'e kopyalanır)
├── locales/               tr / en dil dosyaları
└── nircmd.exe, ikonlar
hardware/
├── NewArduino/            Pro Micro firmware (2.0) ve eski firmware yedeği
├── Nextion/               Ekran tasarımı (dsplay.HMI) ve derlenmiş dosya (dsplay.tft)
└── STDECK/                İlk prototip firmware (sadece HID)
installer/                 Inno Setup betiği
tests/                     Otomatik testler
docs/ui_prototype/         Yeni arayüzün ilk tıklanabilir taslağı
NexStudio.spec, build.bat  Exe derleme
```

## Kurulum (kullanıcılar)

[Releases](../../releases) sayfasından `NexStudio_Setup_x.y.z.exe` dosyasını indirip kurun. Windows 10/11 gerekir; yeni arayüz Windows'un WebView2 bileşenini kullanır (Windows 11'de hazır gelir, yoksa uygulama klasik görünümle açılır).
Kurulum yönetici izni istemez; sonraki sürümleri uygulama kendisi bulur ve tek tıkla kurar.

### "Windows bilgisayarınızı korudu" uyarısı

Kurulumda mavi bir **Microsoft Defender SmartScreen** penceresi çıkabilir. Bu bir virüs tespiti değildir:

- NexStudio bağımsız, açık kaynak bir projedir ve kurulum dosyası henüz ücretli bir **kod imzalama sertifikasıyla imzalanmamıştır**.
  SmartScreen, yayıncısını tanımadığı ve az indirilmiş yeni dosyalarda bu uyarıyı gösterir.
- Devam etmek için **Ek bilgi → Yine de çalıştır**'a basın.
- Dosyanın değiştirilmediğini doğrulamak için her sürüm notunda verilen **SHA-256** değerini kontrol edebilirsiniz:

  ```powershell
  Get-FileHash .\NexStudio_Setup_x.y.z.exe -Algorithm SHA256
  ```

  Çıkan değer, [Releases](../../releases) sayfasındaki değerle aynı olmalı. Uygulamanın kendi otomatik güncellemesi bu kontrolü her seferinde kendisi yapar.
- Kaynak kodun tamamı bu depodadır; isteyen [Geliştirme](#geliştirme) adımlarıyla kendisi derleyebilir.

> **English:** A blue *"Windows protected your PC"* (SmartScreen) prompt may appear because the installer is not code-signed yet and is a new download.
> It is not a virus detection. Click **More info → Run anyway** and verify the file with the SHA-256 shown in the release notes.

## Geliştirme

```powershell
pip install -r requirements.txt
python src\nexstudio_ui.py
```

Gerçek ayarlarına dokunmadan denemek için ayrı veri klasörü:

```powershell
$env:NEXSTUDIO_DATA_DIR = "$env:TEMP\nexstudio-test"; python src\nexstudio_ui.py
```

Exe ve kurulum: `build.bat` → `dist\NexStudio\NexStudio.exe`, sonra `installer\NexStudio_Setup.iss` dosyasını Inno Setup ile derleyin.

Testler: [tests/README.md](tests/README.md)

## Firmware

1. Arduino IDE'de **Encoder** (Paul Stoffregen) ve **HID-Project** (NicoHood) kütüphanelerini kurun.
2. Kart: *Arduino Leonardo* (Pro Micro 5V/16 MHz).
3. `hardware/NewArduino/NexDeckArduino.ino` dosyasını yükleyin.

NexStudio bağlanınca Sistem Günlüğü'nde `NexDeck tanındı · firmware 2.0 · özellikler: HID, PING` görünür. Seri protokol firmware dosyasının başında açıklanmıştır.

## Eklenti yazma

`%APPDATA%\NexStudio\plugins\` içine bir `.py` dosyası koyun:

```python
PLUGIN_NAME = "Örnek"
ACTIONS = {
    "Kaydet": {"type": "plugin", "plugin_name": PLUGIN_NAME, "function": "save"},
}

def execute(func):
    if func == "save":
        nex.send_hotkey("ctrl+s")   # güvenilir tuş gönderimi (SendInput / USB HID)
        nex.log("Kaydedildi")       # Sistem Günlüğü'ne yazar
```

`nex` nesnesini NexStudio ekler; ayarlar için `nex.get_setting("anahtar", varsayılan)`. Her eklenti kendi thread'inde çalışır.

## Dil ekleme

1. [src/web_ui/lang/en.json](src/web_ui/lang/en.json) dosyasını kopyala, adını dil koduyla değiştir (ör. `fr.json`).
2. `"name"` alanına dilin adını yaz, `"ui"` içindeki değerleri çevir (anahtarlar Türkçe kalır).
3. Dosyayı `%APPDATA%\NexStudio\languages\` klasörüne koy (Ayarlar > Gelişmiş > Diller > Klasörü aç) ve Ayarlar > Dil'den seç.

Dili eklenti olarak da dağıtabilirsin: örnek [src/plugins/dil_deutsch.py](src/plugins/dil_deutsch.py). Eksik metinleri görmek için: `python tools/extract_ui_strings.py fr.json`.
Pull Request ile gönderirsen bir sonraki sürümle herkese gelir.

## Nasıl geliştirildi

NexDeck'in fikri, donanım tasarımı, devresi, kasası ve testleri Ali Mert Taşcı'ya aittir. Yazılım tarafında (NexStudio ve firmware) **yapay zekâ destekli geliştirme araçlarından** yararlanıldı: ChatGPT ve Claude (Anthropic) kod yazımında, hata ayıklamada, arayüz tasarımında ve dokümantasyonda kullanıldı.

Yapay zekâ ile üretilen her değişiklik gerçek cihaz üzerinde denendi. Hangi sorunun neden çıktığı ve nasıl çözüldüğü [CHANGELOG.md](CHANGELOG.md) dosyasında açıkça yazıyor. Kodda gözünüze çarpan bir hata ya da daha iyi bir yöntem olursa Issue açmanız çok değerli.

## Yayınlar ve etkinlikler

### Akademik yayın
- **Ali Mert Taşcı, Muhammed İşci**, *"Kullanıcı Tanımlı Arayüzlere Sahip, Modüler Kontrol Paneli: NexDeck"*
  (*"NexDeck: A Modular Control Panel with User-Defined Interfaces"*), **25. Uluslararası İstanbul Bilimsel Araştırmalar Kongresi**
  (*25th International Istanbul Scientific Research Congress on Life, Engineering, Architecture, and Mathematical Sciences*),
  23–25 Mayıs 2026, İstanbul — sözlü sunum (24 Mayıs 2026).
  - Özet bildiri olarak yayımlandı: *Proceedings Book*, BZT Turan Yayınevi, 2 Haziran 2026, ss. 124–125 (PDF s. 298–299)
  - E-ISBN: `978-9952-610-58-1` · Kitap DOI: [10.30546/19023.978-9952-610-58-1.2026.100.1118](https://doi.org/10.30546/19023.978-9952-610-58-1.2026.100.1118)
  - Kurum: Kayseri Üniversitesi, Teknik Bilimler MYO, Makine ve Metal Teknolojileri Bölümü, Mekatronik · Danışman: Dr. Öğr. Üyesi Muhammed İşci

### Proje pazarları
- **Anadolu Üniversiteler Birliği 5. Ar-Ge Proje Pazarı** — *"NexDeck: Mekatronik Tabanlı, Özelleştirilebilir ve Ekonomik Makro Denetleyici Prototipi"* başvurusu.
- **Kayseri Üniversitesi Startup MYO 2026** — proje posteri.

> **English:** Presented orally at the *25th International Istanbul Scientific Research Congress* (May 23–25, 2026) and published
> as an abstract in its Proceedings Book (pp. 124–125, E-ISBN 978-9952-610-58-1, book DOI above).

## Katkı

Hata bildirimi ve öneriler için Issues açabilir, Pull Request gönderebilirsiniz. Büyük değişikliklerden önce bir Issue ile konuşalım.

## Lisans

NEXSTUDIO ÖZGÜR YAZILIM LİSANSI (NPL-v2) — ücretsiz kalmak ve asıl yapımcıya atıf yapmak şartıyla değiştirilebilir ve paylaşılabilir. Ayrıntılar: [LICENSE.txt](LICENSE.txt)

Telif Hakkı (c) 2026 — Ali Mert Taşcı / NexHub
