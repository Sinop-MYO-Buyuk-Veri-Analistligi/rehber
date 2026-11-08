% BVA109 · Doğrusal talep modeli ve kârı en büyükleyen fiyat (MATLAB / GNU Octave)
% Çalıştırma (depo kök klasöründen):  octave --no-gui ornekler/bva109/octave/fiyat_optimizasyonu.m
% Aynı kod MATLAB'da da değiştirmeden çalışır.

% 1) Varsayımsal fiyat deneyi
fiyat = [150 160 170 180 190 200 210 220]';
satis = [520 495 470 440 420 390 365 340]';
birim_maliyet = 80;

% 2) En küçük kareler: beta = (X'X)^(-1) X'y   (MATLAB'da kısa yol: beta = X \ satis)
X = [ones(size(fiyat)) fiyat];
beta = inv(X' * X) * X' * satis;
a = beta(1); b = beta(2);
printf("Talep fonksiyonu: q(p) = %.2f + (%.4f) * p\n", a, b);
printf("Kontrol (X \\ y): %.4f %.4f\n", X \ satis);

% 3) Kâr K(p) = (p - c)(a + b p) => K'(p) = a + 2 b p - b c = 0 => p* = (b c - a) / (2 b)
p_opt = (b * birim_maliyet - a) / (2 * b);
kar = @(p) (p - birim_maliyet) .* (a + b .* p);
printf("En iyi fiyat p* = %.2f TL  (K''(p) = 2b = %.4f < 0)\n", p_opt, 2 * b);
printf("Beklenen satış q(p*) = %.1f adet/hafta, kâr = %.0f TL/hafta\n", a + b * p_opt, kar(p_opt));

% 4) Sayısal doğrulama: -K(p) fonksiyonunu en küçükleyerek aynı fiyatı bulalım
p_sayisal = fminsearch(@(p) -kar(p), 180);
printf("fminsearch ile bulunan fiyat: %.2f TL\n", p_sayisal);
