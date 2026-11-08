* BVA107 · Mobil ve Web siparişlerinin sepet tutarı farklı mı? (SPSS sözdizimi).
* Bu dosya ücretsiz SPSS benzeri GNU PSPP ile de çalışır ve otomatik test edilmiştir.
* Önce python ornekler/bva107/python/kanal_sepet_testi.py ile CSV dosyasını üretin
* veya depodaki hazır dosyayı kullanın. FILE yolunu kendi bilgisayarınıza göre değiştirin.

GET DATA
  /TYPE=TXT
  /FILE='ornekler/bva107/siparis_tutarlari_2025.csv'
  /ENCODING='UTF8'
  /ARRANGEMENT=DELIMITED
  /DELIMITERS=','
  /FIRSTCASE=2
  /VARIABLES=siparis_id A10 kanal A10 tutar F12.2.

* Kanalı sayısal koda çevir (bazı testler sayısal grup değişkeni ister).
RECODE kanal ('Mobil'=1) ('Web'=2) INTO kanal_kod.
VALUE LABELS kanal_kod 1 'Mobil' 2 'Web'.
EXECUTE.

* 1) Betimsel istatistik ve ortalamanın %95 güven aralığı.
EXAMINE VARIABLES=tutar BY kanal_kod
  /STATISTICS=DESCRIPTIVES
  /PLOT=NONE.

* 2) Bağımsız örneklemler t-testi (SPSS hem eşit varyans hem Welch satırını verir).
T-TEST GROUPS=kanal_kod(1 2)
  /VARIABLES=tutar
  /CRITERIA=CI(.95).

* 3) Parametrik olmayan kontrol: Mann-Whitney U.
NPAR TESTS
  /M-W=tutar BY kanal_kod(1 2).
