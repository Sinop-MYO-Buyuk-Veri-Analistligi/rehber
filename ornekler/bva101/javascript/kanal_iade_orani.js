// BVA101 · Aynı problem üç dilde: satış kanalına göre iade oranı (JavaScript / Node.js)
// Çalıştırma (depo kök klasöründen):  node ornekler/bva101/javascript/kanal_iade_orani.js
// Yalnızca dilin temel yapıları ve Node.js'in yerleşik "fs" modülü kullanıldı.

const fs = require("fs");

const DOSYA = "ornekler/veri/siparisler.csv";
const ESIK = 0.10; // %10 ve üzeri iade oranı "dikkat" gerektirir

function oranHesapla(pay, payda) {
  // Payda sıfırsa 0 döndürür; böylece sıfıra bölme olmaz
  if (payda === 0) return 0;
  return pay / payda;
}

// 1) Dosyayı oku ve her kanal için say
const satirlar = fs.readFileSync(DOSYA, "utf-8").trim().split(/\r?\n/);
const basliklar = satirlar[0].split(",");
const kanalSutunu = basliklar.indexOf("kanal");
const iadeSutunu = basliklar.indexOf("iade");

const sayac = {}; // Örnek yapı: { Mobil: { siparis: 120, iade: 9 }, ... }
for (const satir of satirlar.slice(1)) {
  const alanlar = satir.split(","); // Bu dosyada alan içinde virgül yok; gerçek projede bir CSV kütüphanesi kullanın
  const kanal = alanlar[kanalSutunu];
  if (!(kanal in sayac)) sayac[kanal] = { siparis: 0, iade: 0 };
  sayac[kanal].siparis += 1;
  if (alanlar[iadeSutunu] === "1") sayac[kanal].iade += 1;
}

// 2) Sonuçları tablo biçiminde yazdır
console.log("Kanal".padEnd(10) + "Sipariş".padStart(9) + "İade".padStart(7) + "Oran".padStart(8));
let toplamSiparis = 0;
let toplamIade = 0;
for (const kanal of Object.keys(sayac).sort()) {
  const s = sayac[kanal];
  const oran = oranHesapla(s.iade, s.siparis);
  const uyari = oran >= ESIK ? "  <- DİKKAT" : "";
  console.log(
    kanal.padEnd(10) + String(s.siparis).padStart(9) + String(s.iade).padStart(7) +
    ((oran * 100).toFixed(1) + "%").padStart(8) + uyari
  );
  toplamSiparis += s.siparis;
  toplamIade += s.iade;
}
console.log("TOPLAM".padEnd(10) + String(toplamSiparis).padStart(9) + String(toplamIade).padStart(7) +
  ((oranHesapla(toplamIade, toplamSiparis) * 100).toFixed(1) + "%").padStart(8));
