# NexDeck Prototip Maliyet Dökümü

Bu tablo, 2026 prototip aşamasında satın alınan elektronik bileşenlerin `Maliyet.txt` kaydındaki birim/kalem fiyatlarından oluşturulmuştur. Fiyatlar tedarikçiye ve kura göre değişebilir.

## Bileşen Listesi (`Maliyet.txt`)

| Bileşen | Adet | Tutar (TL) | Not |
|---|---:|---:|---|
| Nextion ekran | 1 | 2.008,80 TL | 3.5" dokunmatik ekran (NX4832T035 / Discovery) |
| Arduino Micro | 1 | 617,36 TL | ATmega32U4 — alternatif tam boyutlu kart |
| Arduino Pro Micro | 1 | 316,16 TL | ATmega32U4 — docs/DONANIM.md önerilen kart |
| Push Buton | 5 | 150,00 TL | Mekanik / push buton (toplam 5 adet) |
| Kablo Çeşitleri | Set | 100,00 TL | Jumper ve bağlantı kabloları |
| Pasif Buzzer | 1 | 15,00 TL | 12 mm pasif buzzer |
| Encoder | 1 | 50,00 TL | KY-040 butonlu döner enkoder |

## Toplam Özeti

| Yapılandırma | Elektronik Toplam | 3D Baskı Kasa Dahil (Tahmini +100 TL)* |
|---|---:|---:|
| **Arduino Pro Micro ile (Önerilen — `docs/DONANIM.md`)** | **2.639,96 TL** | ~2.739,96 TL |
| **Arduino Micro ile (İlk Prototip)** | **2.941,16 TL** | ~3.041,16 TL |
| *Ham `Maliyet.txt` toplamı (her iki Arduino kartı birlikte)* | *3.257,32 TL* | — |

### Notlar
- `Maliyet.txt` içinde hem **Arduino Micro** (`617,36 TL`) hem de **Arduino Pro Micro** (`316,16 TL`) yer almaktadır; tek bir cihaz kurulumu için bu iki ATmega32U4 karttan **yalnızca biri** yeterlidir.
- `*` 3D baskı PLA/PETG kasa maliyeti (~100 TL) ham `Maliyet.txt` dosyasında yer almayıp proje dokümanlarında ayrı kalem olarak belirtilmiştir.
- Toplam prototip maliyeti, benzer özelliklerdeki ticari makro kontrol panellerinin yaklaşık yarısı düzeyindedir.
