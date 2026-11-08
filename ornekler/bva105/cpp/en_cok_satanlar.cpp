// BVA105 · En çok satan K ürün: unordered_map + priority_queue (min-yığın) — C++17
// Derleme ve çalıştırma (depo kök klasöründen):
//   g++ -O2 -std=c++17 ornekler/bva105/cpp/en_cok_satanlar.cpp -o en_cok && ./en_cok

#include <algorithm>
#include <fstream>
#include <iostream>
#include <queue>
#include <sstream>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;
using Kayit = pair<int, string>;  // (adet, urun_id)

vector<string> alanlara_ayir(const string& satir) {
    vector<string> alanlar;
    string alan;
    stringstream ss(satir);
    while (getline(ss, alan, ',')) alanlar.push_back(alan);
    return alanlar;
}

int main() {
    const size_t K = 5;

    // 1) Karma tablo: ürün -> toplam adet
    unordered_map<string, int> satis;
    ifstream kalemler("ornekler/veri/siparis_kalemleri.csv");
    string satir;
    getline(kalemler, satir);  // başlık satırını atla
    while (getline(kalemler, satir)) {
        auto a = alanlara_ayir(satir);
        satis[a[1]] += stoi(a[2]);
    }

    unordered_map<string, string> urun_adi;
    ifstream urunler("ornekler/veri/urunler.csv");
    getline(urunler, satir);
    while (getline(urunler, satir)) {
        auto a = alanlara_ayir(satir);
        urun_adi[a[0]] = a[1];
    }

    // 2) K boyutlu min-yığın: greater<> ile en küçük eleman tepede durur
    priority_queue<Kayit, vector<Kayit>, greater<Kayit>> yigin;
    for (const auto& [urun, adet] : satis) {
        if (yigin.size() < K) {
            yigin.push({adet, urun});
        } else if (adet > yigin.top().first) {
            yigin.pop();
            yigin.push({adet, urun});
        }
    }

    // 3) Büyükten küçüğe sırala ve yazdır
    vector<Kayit> sonuc;
    while (!yigin.empty()) { sonuc.push_back(yigin.top()); yigin.pop(); }
    reverse(sonuc.begin(), sonuc.end());

    cout << satis.size() << " farklı ürün içinde en çok satan " << K << " ürün:\n";
    for (size_t i = 0; i < sonuc.size(); ++i) {
        cout << i + 1 << ". " << sonuc[i].second << " " << urun_adi[sonuc[i].second]
             << " -> " << sonuc[i].first << " adet\n";
    }
    return 0;
}
