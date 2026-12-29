# Test Notları

## Çalıştırma

```bash
python -m pytest -q tests/test_api.py
```

`client` fixture'ı her testte `tmp_path` altında ayrı bir SQLite veritabanı
oluşturur ve `DB_PATH` değerini o dosyaya yönlendirir. Böylece testler
`data/tarih.db` içindeki gerçek/seed verilerini okumaz veya değiştirmez.

## Senaryolar

| Test | Kapsam |
| --- | --- |
| T1 | Boş veritabanında olay listesinin `200` ve `[]` dönmesi |
| T2 | Geçerli POST isteğinin `201`, kimlik ve kayıt bilgileri döndürmesi |
| T3 | Başlık olmadan POST isteğinin JSON hata ile `400` dönmesi |
| T4 | Olmayan olay kimliğinin JSON hata ile `404` dönmesi |
| T5 | PUT ile kategori/açıklama güncellenmesi ve GET ile doğrulanması |
| T6 | DELETE sonrası `204` ve aynı kimlik için GET `404` |
| T7 | Başlık parçasıyla büyük/küçük harf duyarsız arama |
| T8 | Flask uygulaması yeniden oluşturulduktan sonra dosya DB kayıtlarının korunması |
| T9 | Bozuk JSON gövdesinin JSON hata ile `400` dönmesi |
| T10 | API kökünün adı ve endpoint listesini JSON olarak döndürmesi |

## Son doğrulama

```text
10 passed
```
