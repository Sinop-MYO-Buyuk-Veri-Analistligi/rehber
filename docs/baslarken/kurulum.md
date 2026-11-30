---
title: Kurulum
description: Python, R, Git, Java, veritabanları ve grafik arayüzlü araçların kurulumu; örnekleri çalıştırma ve sık karşılaşılan sorunlar.
---

# Kurulum

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Önce Python</span><span>Kurulumsuz: Colab</span><span>Sık hatalar</span></div>

- Örneklerin çoğu için yalnızca **Python** yeterli; diğer araçları ilgili dersin uygulamasına gelince kurun.
- Hiç kurulum yapmadan başlamak için tarayıcıda çalışan ücretsiz [Google Colab](https://colab.research.google.com/): `notebooks/` klasöründeki defterler ilk hücrede depoyu indirir, veri setiyle birlikte hazır gelir.
- Bir hata mı aldınız? En sık altı sorunun çözümü sayfanın sonunda.
</div>

## 1. Python

Örnekler **Python 3.12 ve 3.13** ile test edilmiştir. Python 3.11 ve üstü genellikle sorunsuz çalışır.

=== "Windows"

    1. <https://www.python.org/downloads/> adresinden Python'ı indirin.
    2. Kurulumun ilk ekranında **"Add python.exe to PATH"** kutusunu işaretleyin.
    3. *Komut İstemi* veya *PowerShell* açıp `python --version` yazarak kurulumu doğrulayın.

=== "macOS"

    1. <https://www.python.org/downloads/> adresinden yükleyiciyi indirin veya Homebrew ile kurun: `brew install python`.
    2. *Terminal* açıp `python3 --version` yazın.

=== "Linux (Ubuntu/Debian)"

    ```bash
    sudo apt update
    sudo apt install python3 python3-venv python3-pip
    python3 --version
    ```

### Depoyu indirip sanal ortam kurmak

**Sanal ortam** (*virtual environment*), her proje için ayrı bir paket klasörüdür. Projeler birbirinin paket sürümünü bozmaz.

```bash
git clone https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber.git
cd rehber

python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements-ornekler.txt
```

??? info "Alternatifler: Anaconda ve uv"
    - **Anaconda / Miniconda:** Bilimsel paketleri hazır getiren dağıtımdır. Kurumsal ortamlarda yaygındır. Ticari kullanım koşullarını kurumunuzla kontrol edin.
    - **uv:** Hızlı, yeni nesil bir paket ve sanal ortam yöneticisidir. `uv venv` ve `uv pip install -r requirements-ornekler.txt` komutlarıyla aynı işi yapar.

??? info "Kod editörü: Visual Studio Code"

    [VS Code](https://code.visualstudio.com/) ücretsizdir. **Python** ve **Jupyter** eklentilerini kurun. Örneklerdeki `# %%` satırları VS Code'da çalıştırılabilir **hücreler** oluşturur. Böylece bir `.py` dosyasını defter gibi adım adım çalıştırabilirsiniz.

## 2. R ve RStudio

??? info "R ve RStudio kurulum adımları"

    R örnekleri (BVA101, BVA103, BVA104, BVA108, BVA121, BVA201, BVA205, BVA207) için:

    1. R'yi <https://cran.r-project.org/> adresinden kurun (4.3 veya üstü).
    2. Editör olarak [RStudio Desktop](https://posit.co/download/rstudio-desktop/) veya Posit'in yeni editörü **Positron**'u kurun.
    3. Gerekli paketleri bir kez kurun:

    ```r
    install.packages(c("tidyverse", "forecast", "igraph", "psych"))
    ```

## 3. Git ve GitHub

??? info "Git kurulumu ve ilk ayar"

    - Git'i <https://git-scm.com/downloads> adresinden kurun. Kurulumdan sonra adınızı ve e-postanızı tanımlayın:

        ```bash
        git config --global user.name "Adınız Soyadınız"
        git config --global user.email "eposta@ornek.com"
        ```

    - Ücretsiz bir [GitHub](https://github.com/) hesabı açın. Öğrenciyseniz **GitHub Education** öğrenci paketine üniversite e-postanızla başvurabilirsiniz.
    - Portfolyonuzu nasıl kuracağınız için: [Portfolyo ve GitHub](../kariyer/portfolyo.md).

## 4. Diğer diller ve büyük veri araçları

??? info "Araç tablosu ve Docker ipucu"

    | Araç | Hangi örnek? | Kurulum |
    |---|---|---|
    | **Node.js** (JavaScript) | BVA101 | <https://nodejs.org/> · LTS sürümü |
    | **Java (JDK 17 veya 21)** | BVA105, BVA106 (Spark için zorunlu) | [Eclipse Temurin](https://adoptium.net/) |
    | **C++ derleyici** | BVA105 | Windows: [MSYS2](https://www.msys2.org/) ile `g++` · macOS: `xcode-select --install` · Linux: `sudo apt install g++` |
    | **PySpark, DuckDB** | BVA106, BVA207 | `requirements-ornekler.txt` ile gelir. PySpark için Java gerekir. |
    | **GNU Octave** | BVA109 | <https://octave.org/download> (MATLAB'a ücretsiz alternatif) |
    | **PostgreSQL** | BVA112 | <https://www.postgresql.org/download/> |
    | **MySQL / MariaDB** | BVA112 | <https://dev.mysql.com/downloads/> veya <https://mariadb.org/download/> |
    | **SQL Server Express / Developer** | BVA112 | <https://www.microsoft.com/sql-server/sql-server-downloads> |

    !!! tip "Veritabanlarını Docker ile kurmak"
        [Docker](https://www.docker.com/) kuruluysa veritabanlarını tek komutla deneyebilirsiniz. Örneğin:

        ```bash
        docker run --name bva-pg -e POSTGRES_PASSWORD=bva -p 5432:5432 -d postgres:16
        ```

## 5. Grafik arayüzlü araçlar

??? info "Araç tablosu ve lisanslar"

    | Araç | Ders | Lisans / erişim |
    |---|---|---|
    | **Microsoft Excel** | BVA107, BVA109, BVA113, BVA108, BVA201 | Ücretli. Üniversiteniz Microsoft 365 sağlıyorsa öğrenci hesabınızla ücretsiz olabilir. Ücretsiz web sürümü de vardır. |
    | **Google E-Tablolar** | BVA113 | Ücretsiz (Google hesabı) |
    | **LibreOffice Calc** | BVA113 | Ücretsiz, açık kaynak |
    | **IBM SPSS Statistics** | BVA107, BVA121 | Ücretli. Kurumsal lisans veya deneme sürümü. Ücretsiz alternatifler: **jamovi**, **JASP**, **PSPP** |
    | **jamovi** | BVA121 | Ücretsiz: <https://www.jamovi.org/> |
    | **KNIME Analytics Platform** | BVA102, BVA104 | Ücretsiz: <https://www.knime.com/downloads> |
    | **Power BI Desktop** | BVA209 | Ücretsiz (yalnızca Windows). Paylaşım için Power BI hizmeti lisansı gerekir. |
    | **Tableau Public** | BVA209 | Ücretsiz. Çalışmalar herkese açık yayımlanır. |
    | **Gephi** | BVA205 | Ücretsiz: <https://gephi.org/> |
    | **Power Query** | BVA103 | Excel ve Power BI içinde gelir |

## 6. Örnekleri çalıştırmak ve test etmek

Tüm komutları **deponun kök klasöründen** çalıştırın:

```bash
python ornekler/bva101/python/kanal_iade_orani.py
Rscript ornekler/bva101/r/kanal_iade_orani.R
node ornekler/bva101/javascript/kanal_iade_orani.js
```

Depodaki bütün örnekleri tek komutla çalıştırıp sonuçlarını raporlamak için:

```bash
python scripts/ornekleri_test_et.py --hizli     # uzun süren örnekleri atlar
python scripts/ornekleri_test_et.py bva107      # yalnızca bir dersin örnekleri
```

Bilgisayarınızda kurulu olmayan araçların (ör. R, Octave) örnekleri otomatik olarak **atlanır**, hata sayılmaz.

## 7. Sık karşılaşılan sorunlar

??? failure "Türkçe karakterler bozuk görünüyor (Ä±, ?stanbul)"
    Dosyalar **UTF-8** kodlamasındadır.

    - **Python (Windows):** `set PYTHONUTF8=1` (Komut İstemi) veya `$env:PYTHONUTF8=1` (PowerShell) komutunu çalıştırın.
    - **Excel'de CSV açarken:** *Veri > Metinden/CSV'den* yolunu kullanın ve **65001: Unicode (UTF-8)** kodlamasını seçin.
    - **MySQL:** Bağlantıdan sonra `SET NAMES utf8mb4;` çalıştırın.

??? failure "FileNotFoundError: ornekler/veri/... bulunamadı"
    Komutu deponun kök klasöründe çalıştırmıyorsunuz. `cd rehber` ile kök klasöre geçin.

??? failure "ModuleNotFoundError: No module named 'pandas'"
    Sanal ortam etkin değil veya paketler kurulmamış. Sanal ortamı etkinleştirip `pip install -r requirements-ornekler.txt` komutunu tekrar çalıştırın.

??? failure "PySpark: JAVA_HOME is not set"
    Java (JDK 17 veya 21) kurulu değil veya yolu tanımlı değil. Temurin JDK'yı kurup terminali yeniden açın. Gerekirse `JAVA_HOME` ortam değişkenini JDK klasörüne ayarlayın.

??? failure "Excel'de CSV tek sütun hâlinde açılıyor"
    Türkçe bölge ayarlarında Excel liste ayırıcı olarak **noktalı virgül** bekler. Depodaki CSV dosyaları virgülle ayrılmıştır. *Veri > Metinden/CSV'den* ile içe aktarırken ayırıcı olarak **virgül** seçin.

??? failure "Excel formülleri İngilizce ve benim Excel'im Türkçe"
    Formüller dil ayarına göre otomatik çevrilir. Dosyayı açtığınızda `XLOOKUP` sizde `ÇAPRAZARA` olarak görünür. Formül adlarının karşılıkları için [BVA113 formül sözlüğüne](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md) bakın.
