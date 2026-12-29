# Eren'in Tarih REST API'si

Flask ve SQLite ile hazırlanmış tarihi olay arşivi. API; Osmanlı ve dünya
tarihinden olayları listeler, başlığa göre arar ve kayıtların eklenmesine,
güncellenmesine ve silinmesine izin verir. `/site` adresinde aynı veritabanını
kullanan mobil uyumlu web arayüzü bulunur.

## Gereksinimler

- Python 3.11 veya üzeri
- `requirements.txt` içindeki Flask ve pytest paketleri

## Kurulum ve çalıştırma

```bash
python -m venv .venv
```

Sanal ortamı etkinleştirdikten sonra:

```bash
python -m pip install -r requirements.txt
python seed.py
python app.py
```

Uygulama varsayılan olarak `http://127.0.0.1:5000` adresinde çalışır.
`python seed.py` ilk çalıştırmada sekiz örnek olay ekler; yeniden çalıştırmak
aynı başlıklı kayıtları çoğaltmaz.

Varsayılan SQLite dosyası `data/tarih.db` konumundadır. Başka bir dosya seçmek
için `DB_PATH` ortam değişkenini uygulamayı başlatmadan önce ayarlayın:

```bash
DB_PATH=/tmp/tarih-test.db python app.py
```

PowerShell'de:

```powershell
$env:DB_PATH = "C:\temp\tarih-test.db"
python app.py
```

## Web arayüzü

- `/site`: Olayları kartlarla listeler; başlıkta arama yapar ve kayıt ekleme,
  düzenleme, silme işlemlerini REST API üzerinden gerçekleştirir.
- Arka plan, düşük opaklıklı hilal-yıldız motifiyle bordo ve altın tonlarında
  tasarlanmıştır; düzen küçük ekranlara uyum sağlar.

## API uçları

| Yöntem | Yol | Açıklama |
| --- | --- | --- |
| `GET` | `/` | API bilgileri ve uç noktalar |
| `GET` | `/site` | Web arayüzü |
| `GET` | `/api/olaylar` | Tüm olaylar |
| `GET` | `/api/olaylar?q=malazgirt` | Başlıkta büyük/küçük harfe duyarsız arama |
| `GET` | `/api/olaylar/<id>` | Tek olay |
| `POST` | `/api/olaylar` | Yeni olay oluştur |
| `PUT` | `/api/olaylar/<id>` | Olayı güncelle |
| `DELETE` | `/api/olaylar/<id>` | Olayı sil |

Olay JSON alanları `baslik`, `kategori`, `yil` ve `aciklama` şeklindedir.
`baslik`, `kategori` ve `aciklama` boş bırakılamaz; başlık en fazla 200
karakter, `yil` ise isteğe bağlı olarak 1000–2026 arasında bir tam sayı olmalıdır.
`yil` gönderilmezse veya `null` ise olayın yılı belirtilmemiş kabul edilir.
Hatalı istekler `{"hata": "..."}` biçiminde JSON döndürür.

Örnek:

```bash
curl -X POST http://127.0.0.1:5000/api/olaylar \
  -H "Content-Type: application/json" \
  -d '{"baslik":"Örnek olay","kategori":"Bilim ve Kültür","yil":1969,"aciklama":"Kısa tarihçe."}'
```

## Testler

Her pytest testi `tmp_path` altında kendi SQLite dosyasını kullanır; varsayılan
`data/tarih.db` testlerden etkilenmez.

```bash
python -m pytest -q
```

T1–T10 kapsamı ve son doğrulama bilgileri için [TEST_NOTLARI.md](TEST_NOTLARI.md)
dosyasına bakın.
