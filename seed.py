"""Insert a small, repeatable collection of historical events."""

from db import get_db, init_db


EVENTS = (
    (
        "Osmanlı Beyliği'nin Kuruluşu",
        "Osmanlı Tarihi",
        1299,
        "Osman Gazi tarafından Söğüt ve Domaniç çevresinde temelleri atılan beylik, "
        "üç kıtaya hükmeden büyük bir imparatorluğa dönüştü.",
    ),
    (
        "İstanbul'un Fethi",
        "Savaş",
        1453,
        "Fatih Sultan Mehmet komutasındaki Osmanlı ordusunun İstanbul'u fethetmesiyle "
        "Orta Çağ sona erdi ve Yeni Çağ başladı.",
    ),
    (
        "Piri Reis'in Dünya Haritası",
        "Bilim ve Kültür",
        1513,
        "Osmanlı denizcisi ve haritacısı Piri Reis, Amerika kıtasının kıyılarını da "
        "içeren ünlü dünya haritasını Gelibolu'da çizdi.",
    ),
    (
        "Mohaç Meydan Muharebesi",
        "Savaş",
        1526,
        "Kanuni Sultan Süleyman komutasındaki Osmanlı ordusunun yaklaşık iki saatte "
        "kazandığı tarihi zaferle Macaristan'ın büyük bölümü Osmanlı hakimiyetine girdi.",
    ),
    (
        "Süleymaniye Camii'nin Açılışı",
        "Bilim ve Kültür",
        1557,
        "Mimar Sinan'ın kalfalık eseri olan Süleymaniye Camii ve külliyesi, "
        "İstanbul'un siluetini şekillendiren en önemli yapılardandır.",
    ),
    (
        "Karlofça Antlaşması",
        "Antlaşma",
        1699,
        "Osmanlı Devleti'nin Batı'da ilk kez büyük çapta toprak kaybettiği bu "
        "antlaşma, Osmanlı diplomasisinde yeni bir dönemin başlangıcı oldu.",
    ),
    (
        "Tanzimat Fermanı'nın İlanı",
        "Osmanlı Tarihi",
        1839,
        "Sultan Abdülmecid döneminde Gülhane Hatt-ı Hümayunu ile hukuk, vergi ve "
        "vatandaşlık alanlarında modernleşme adımları atıldı.",
    ),
    (
        "Çanakkale Deniz Zaferi",
        "Savaş",
        1915,
        "18 Mart 1915'te kazanılan Çanakkale Deniz Zaferi, Türk tarihinin en önemli "
        "savunma başarılarından biri olarak tarihe geçti.",
    ),
    (
        "Malazgirt Meydan Muharebesi",
        "Savaş",
        1071,
        "Alparslan komutasındaki Türk ordusunun Bizans'a karşı kazandığı zafer, "
        "Anadolu'nun Türkleşmesi sürecinde belirleyici bir dönüm noktası oldu.",
    ),
    (
        "Dandanakan Savaşı",
        "Savaş",
        1040,
        "Selçuklu Türkmenleri'nin Gazneliler karşısında kazandığı Dandanakan Zaferi, "
        "Büyük Selçuklu Devleti'nin kurucularının tarih sahnesindeki gücünü artırdı.",
    ),
    (
        "Kösedağ Savaşı",
        "Savaş",
        1243,
        "Moğolların Anadolu Selçuklu Devleti karşısında kazandığı zafer, devletin "
        "güç dengelerini önemli ölçüde değiştirdi.",
    ),
    (
        "Ankara Savaşı",
        "Savaş",
        1402,
        "Yıldırım Bayezid ile Timur arasında Ankara'da yapılan savaş Osmanlı Devleti'nde "
        "Fetret Devri olarak bilinen yaklaşık 11 yıllık kargaşayı başlatdı.",
    ),
    (
        "Yavuz Sultan Selim'in Çaldıran Zaferi",
        "Savaş",
        1514,
        "Yavuz Sultan Selim komutasındaki Osmanlı ordusu, Çaldıran Ovası'nda Safevî "
        "ordusunu yenerek Doğu Anadolu'nun Osmanlı egemenliğini kesinleştirdi.",
    ),
    (
        "Preveze Deniz Zaferi",
        "Savaş",
        1538,
        "Barbaros Hayreddin Paşa'nın Akdeniz'de Habsburg-İspanyol donanmasını yenmesi "
        "Osmanlı'nın denizlerdeki hâkimiyetini uzun süre pekiştirdi.",
    ),
    (
        "Lale Devri'nin Başlangıcı",
        "Osmanlı Tarihi",
        1718,
        "Pasarofça Antlaşması'nın ardından başlayan dönem, kültür, sanat ve değişen "
        "şehir yaşamı açısından Osmanlı tarihinde ayrı bir yere sahiptir.",
    ),
    (
        "Osmanlı-Rus Savaşı'nın Sonu",
        "Antlaşma",
        1774,
        "Küçük Kaynarca Antlaşması'yla sona eren savaş, Osmanlı Devleti'nin ciddi "
        "diplomatik ve toprak kayıpları yaşadığı dönemin önemli anlarından oldu.",
    ),
    (
        "Vatan Yahut Silistre",
        "Bilim ve Kültür",
        1873,
        "Namık Kemal'in yazdığı bu tiyatro eseri, vatan, özgürlük ve bağımsızlık "
        "duygularını gündeme getirerek Osmanlı edebiyatında etkili oldu.",
    ),
    (
        "Amasya Genelgesi",
        "İnkılap Tarihi",
        1919,
        "Mustafa Kemal Paşa'nın Havza ve Amasya'da yayımladığı tam bağımsızlık "
        "vurgusu yapan bildiri, Millî Mücadele'nin ilk önemli adımlarından oldu.",
    ),
    (
        "Büyük Taarruz",
        "Savaş",
        1922,
        "30 Ağustos'ta Başkomutan Mustafa Kemal Paşa'nın önderliğinde başlatılan "
        "taarruz, Kurtuluş Savaşı'nın seyrini kesin olarak değiştirdi.",
    ),
    (
        "Saltanatın Kaldırılması",
        "İnkılap Tarihi",
        1922,
        "Türkiye Büyük Millet Meclisi'nin 1 Kasım 1922'de aldığı kararla Osmanlı "
        "saltanatına son verildi ve egemenlik halka ait devlet anlayışı pekişti.",
    ),
)


def seed_database() -> int:
    """Create the schema and insert missing seed events; return the insert count."""
    init_db()
    with get_db() as connection:
        existing_titles = {
            row["baslik"]
            for row in connection.execute("SELECT baslik FROM olay").fetchall()
        }
        new_events = [event for event in EVENTS if event[0] not in existing_titles]
        connection.executemany(
            """
            INSERT INTO olay (baslik, kategori, yil, aciklama)
            VALUES (?, ?, ?, ?)
            """,
            new_events,
        )
    return len(new_events)


if __name__ == "__main__":
    inserted_count = seed_database()
    print(f"{inserted_count} tarihi olay eklendi.")
