* BVA121 · Müşteri memnuniyeti anketi analizi (SPSS sözdizimi; GNU PSPP ile test edildi).
* FILE yolunu kendi bilgisayarınıza göre değiştirin.

GET DATA
  /TYPE=TXT
  /FILE='ornekler/bva121/anket_yanitlari.csv'
  /ENCODING='UTF8'
  /ARRANGEMENT=DELIMITED
  /DELIMITERS=','
  /FIRSTCASE=2
  /VARIABLES=katilimci A5 yas_grubu A6 kanal A10 m1 F1.0 m2 F1.0 m3 F1.0 m4 F1.0 m5 F1.0 tavsiye A6.

VARIABLE LABELS
  m1 'Ürünler açıklamalara uygundur'
  m2 'Kargo süresi beklentimi karşılar'
  m3 'Fiyatlar kaliteye göre makuldür'
  m4 'Müşteri hizmetleri sorunumu çözer'
  m5 'Genel olarak memnunum'.
VALUE LABELS m1 m2 m3 m4 m5
  1 'Kesinlikle katılmıyorum' 2 'Katılmıyorum' 3 'Kararsızım' 4 'Katılıyorum' 5 'Kesinlikle katılıyorum'.

* 1) Betimsel: frekans tabloları.
FREQUENCIES VARIABLES=kanal yas_grubu tavsiye.

* 2) Güvenilirlik: Cronbach alfa (ölçeğin iç tutarlılığı).
RELIABILITY
  /VARIABLES=m1 m2 m3 m4 m5
  /SCALE('Memnuniyet') ALL
  /MODEL=ALPHA
  /SUMMARY=TOTAL.

* 3) Ölçek puanı ve kanala göre ortalamalar.
COMPUTE memnuniyet = MEAN(m1, m2, m3, m4, m5).
EXECUTE.
MEANS TABLES=memnuniyet BY kanal.

* Kanallar arası fark anlamlı mı? Tek yönlü ANOVA (grup değişkeni sayısal olmalı).
RECODE kanal ('Mobil'=1) ('Web'=2) ('Pazaryeri'=3) INTO kanal_kod.
VALUE LABELS kanal_kod 1 'Mobil' 2 'Web' 3 'Pazaryeri'.
EXECUTE.
ONEWAY memnuniyet BY kanal_kod
  /STATISTICS=DESCRIPTIVES HOMOGENEITY.

* 4) Çapraz tablo ve ki-kare: kanal ile tavsiye etme ilişkili mi?
CROSSTABS
  /TABLES=kanal BY tavsiye
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW.
