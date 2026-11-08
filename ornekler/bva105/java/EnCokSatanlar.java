// BVA105 · En çok satan K ürün: HashMap + PriorityQueue (min-yığın) — Java
// Çalıştırma (depo kök klasöründen, Java 11+):  java ornekler/bva105/java/EnCokSatanlar.java

import java.io.IOException;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.*;

public class EnCokSatanlar {
    static final int K = 5;

    public static void main(String[] args) throws IOException {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8)); // Türkçe karakterler için
        // 1) Karma tablo: ürün -> toplam adet
        Map<String, Integer> satis = new HashMap<>();
        List<String> satirlar = Files.readAllLines(Path.of("ornekler/veri/siparis_kalemleri.csv"), StandardCharsets.UTF_8);
        for (String satir : satirlar.subList(1, satirlar.size())) {
            String[] alan = satir.split(",");      // siparis_id, urun_id, adet, ...
            satis.merge(alan[1], Integer.parseInt(alan[2]), Integer::sum);
        }

        Map<String, String> urunAdi = new HashMap<>();
        List<String> urunler = Files.readAllLines(Path.of("ornekler/veri/urunler.csv"), StandardCharsets.UTF_8);
        for (String satir : urunler.subList(1, urunler.size())) {
            String[] alan = satir.split(",");
            urunAdi.put(alan[0], alan[1]);
        }

        // 2) K boyutlu min-yığın: tepede en küçük adetli ürün durur
        PriorityQueue<Map.Entry<String, Integer>> yigin =
                new PriorityQueue<>(Map.Entry.comparingByValue());
        for (Map.Entry<String, Integer> e : satis.entrySet()) {
            if (yigin.size() < K) {
                yigin.add(e);
            } else if (e.getValue() > yigin.peek().getValue()) {
                yigin.poll();
                yigin.add(e);
            }
        }

        // 3) Büyükten küçüğe sırala ve yazdır
        List<Map.Entry<String, Integer>> sonuc = new ArrayList<>(yigin);
        sonuc.sort((a, b) -> b.getValue() - a.getValue());
        System.out.printf("%d farklı ürün içinde en çok satan %d ürün:%n", satis.size(), K);
        int sira = 1;
        for (Map.Entry<String, Integer> e : sonuc) {
            System.out.printf("%d. %s %-25s %4d adet%n", sira++, e.getKey(), urunAdi.get(e.getKey()), e.getValue());
        }
    }
}
