"""BVA106 · 5 milyon olayda il bazında dönüşüm ve ciro özeti (Apache Spark / PySpark).
# test: yavas

Önce veriyi üretin:  python ornekler/bva106/buyuk_veri_uret.py
Çalıştırma (depo kök klasöründen; Java 17+ gerekir):
    python ornekler/bva106/pyspark/il_ozeti.py
"""

import time

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# %% 1) Spark oturumu: local[*] -> bilgisayardaki tüm çekirdekleri kullan
spark = (SparkSession.builder.appName("BVA106-il-ozeti").master("local[*]")
         .config("spark.sql.session.timeZone", "UTC").getOrCreate())
spark.sparkContext.setLogLevel("ERROR")

# %% 2) Okuma: Spark, ay=YYYY-MM klasörlerini otomatik olarak "ay" sütunu yapar (bölümleme)
olaylar = spark.read.parquet("ornekler/bva106/veri_buyuk/olaylar")
t0 = time.time()

# %% 3) Dönüşümler tembeldir (lazy): aşağıdaki satırlar yalnızca bir PLAN oluşturur
ozet = (
    olaylar.groupBy("il")
    .agg(F.sum(F.when(F.col("olay_tipi") == "goruntuleme", 1).otherwise(0)).alias("goruntuleme"),
         F.sum(F.when(F.col("olay_tipi") == "satin_alma", 1).otherwise(0)).alias("satin_alma"),
         F.round(F.sum("tutar_tl"), 0).alias("ciro_tl"))
    .withColumn("donusum_yuzde", F.round(100 * F.col("satin_alma") / F.col("goruntuleme"), 2))
    .orderBy(F.desc("ciro_tl"))
    .limit(5)
)

# %% 4) Eylem (action): show() çağrılınca plan çalıştırılır
ozet.show(truncate=False)
print(f"Toplam olay: {olaylar.count():,} · Süre: {time.time() - t0:.1f} sn")
spark.stop()
