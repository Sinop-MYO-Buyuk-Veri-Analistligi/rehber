# Büyük Veri Analistliği Rehberi

[![Siteyi yayımla](https://github.com/vcicek/buyuk-veri-analistligi-rehberi/actions/workflows/siteyi-yayinla.yml/badge.svg)](https://github.com/vcicek/buyuk-veri-analistligi-rehberi/actions/workflows/siteyi-yayinla.yml)
[![Örnekleri test et](https://github.com/vcicek/buyuk-veri-analistligi-rehberi/actions/workflows/ornekleri-test-et.yml/badge.svg)](https://github.com/vcicek/buyuk-veri-analistligi-rehberi/actions/workflows/ornekleri-test-et.yml)
[![İçerik: CC BY 4.0](https://img.shields.io/badge/içerik-CC%20BY%204.0-blue.svg)](LICENSE-ICERIK.md)
[![Kod: MIT](https://img.shields.io/badge/kod-MIT-green.svg)](LICENSE)

**Mezuniyet sonrası iş hayatında ihtiyaç duyacağınız bilgi, belge ve uygulamalar tek yerde.**

📖 **Web sitesi:** https://vcicek.github.io/buyuk-veri-analistligi-rehberi/

Hazırlayan: **Öğr. Gör. Veysel ÇİÇEK** · Özverili Yapay Zeka Kulübü
Sinop Üniversitesi Meslek Yüksekokulu Büyük Veri Analistliği programının dersleri esas alınarak hazırlanmıştır.

---

## Neler var?

- **24 ders sayfası** (3 yarıyıl): sade özet, sektörde kullanım, TR–EN terim sözlüğü, güncel eğilimler, kariyer araçları ve 2016–2026 kaynakları.
- **Bir problem, üç araç:** Her derste aynı uygulama sektörde en yaygın üç araçla çözülür. Örneğin istatistikte Excel · SPSS · Python, iş zekâsında Power BI · Tableau · Python, bulutta AWS · Azure · Google Cloud.
- **Test edilmiş kod:** Python, R, SQL (PostgreSQL, MariaDB, DuckDB), Spark/Hive, Java, C++, JavaScript, Octave ve SPSS sözdizimi örnekleri otomatik olarak çalıştırılır.
- **Ortak sentetik veri seti:** Hayali "Karadeniz Ticaret" şirketinin müşteri, sipariş, ürün, yorum ve sosyal ağ verileri. Bir dersin çıktısı sonrakinin girdisi olur.
- **Kısa Yollar sayfası:** Sık yapılan 10 işin Python · SQL · R · Excel karşılıkları (üç dilde aynı sonucu verdiği test edildi), klavye kısayolları, hızlı karar tabloları ve 24 dersin kopya kağıtları.
- **Kariyer bölümü:** Meslekler ve sektörler, sertifikalar (2026 değişiklikleriyle), mülakat soruları, portfolyo, işletmede mesleki eğitim.
- **Hukuk ve etik:** KVKK (7499 sayılı Kanun değişiklikleri ve 2026 cezaları), AB Yapay Zekâ Yasası ve Dijital Omnibus takvimi, Türkiye Yapay Zekâ Eylem Planı 2026–2030, adalet ölçütleri uygulaması.

## Dersler

| 1. yarıyıl | 2. yarıyıl | 3. yarıyıl |
|---|---|---|
| BVA101 Programlama Temelleri | BVA102 Veri Madenciliği | BVA201 Uygulamalı Veri Analizi |
| BVA103 Veri Bilimi | BVA104 Makine Öğrenmesinin Temelleri | BVA203 Büyük Veri için Bulut Bilişim |
| BVA105 Veri Yapıları ve Algoritmalar | BVA106 Büyük Veri Teknolojileri | BVA205 Sosyal Ağ Analizi |
| BVA107 İstatistik ve Olasılık | BVA108 İleri Veri Analitiği | BVA207 Özellik Mühendisliği |
| BVA109 Matematik | BVA110 Doğal Dil İşleme (S) | YD101 Yabancı Dil-I |
| BVA113 İleri Ofis Uygulamaları (S) | BVA112 Veritabanı Teknolojileri (S) | BVA209 Veri Görselleştirme (S) |
| BVA119 Medya Okuryazarlığı (S) | BVA118 Üretken Yapay Zekâlar (S) | BVA213 Derin Öğrenmenin Temelleri (S) |
| BVA121 Araştırma Yöntem ve Teknikleri (S) | | BVA219 Yapay Zekâ Teknolojileri (S) |
| | | BVA229 Proje Yönetimi ve Uygulamaları (S) |

(S) = seçmeli

## Hızlı başlangıç

```bash
git clone https://github.com/vcicek/buyuk-veri-analistligi-rehberi.git
cd buyuk-veri-analistligi-rehberi
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements-ornekler.txt

python ornekler/bva101/python/kanal_iade_orani.py   # ilk örnek
python scripts/ornekleri_test_et.py --hizli          # tüm örnekleri test et
```

Komutları her zaman **depo kök klasöründen** çalıştırın. Ayrıntılı kurulum: [docs/baslarken/kurulum.md](docs/baslarken/kurulum.md).

## Depo yapısı

```text
docs/        Web sitesinin sayfaları (MkDocs Material)
ornekler/    Test edilmiş kod örnekleri; ornekler/veri/ ortak veri seti ve üreticisi
scripts/     Test, Excel doğrulama, sözlük/kaynakça üretimi ve depo ayar betikleri
mkdocs.yml   Site ayarları
```

## Siteyi yerelde önizlemek

```bash
pip install -r requirements.txt
mkdocs serve          # http://127.0.0.1:8000
```

## Kendi kopyanızı yayımlamak (fork)

Rehberi kendi dersiniz veya kulübünüz için uyarlamak isterseniz:

1. Sağ üstteki **Fork** düğmesiyle depoyu kendi hesabınıza kopyalayın ve bilgisayarınıza indirin.
2. Site, Colab ve rozet bağlantılarını kendi kullanıcı adınıza çevirin:
   ```bash
   python scripts/repo_ayarla.py KULLANICI_ADINIZ
   ```
3. Değişiklikleri gönderin (`git push`).
4. GitHub'da **Settings → Pages → Build and deployment → Source: GitHub Actions** seçin. Site birkaç dakika içinde yayımlanır.

## Lisans

- İçerik (metin, görsel, sözlük, sentetik veri): [CC BY 4.0](LICENSE-ICERIK.md)
- Kod: [MIT](LICENSE)

Rehber, telif hakkıyla korunan kitap veya makalelerin kopyalarını içermez; bu eserlere yalnızca bağlantı verir.

## Katkı ve iletişim

Hata ve önerilerinizi **Issues** bölümünden bildirebilir, düzeltmelerinizi **Pull Request** olarak gönderebilirsiniz. Ayrıntılar: [Hakkında](docs/hakkinda.md).

> Rehberin taslak metinleri, kodları ve testleri bir yapay zekâ asistanı (Claude) yardımıyla hazırlanmış; olgular güncel kaynaklarla kontrol edilmiş ve kodlar çalıştırılarak doğrulanmıştır.
