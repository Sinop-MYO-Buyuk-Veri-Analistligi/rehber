"""BVA106 · il_ozeti.hql dosyasını, Hadoop kurmadan Spark'ın Hive uyumlu motorunda çalıştırır.
# test: yavas

Spark, Hive meta deposunu ve HiveQL söz dizimini destekler. Bu betik HDFS yolunu
yerel klasörle değiştirip HiveQL ifadelerini sırayla çalıştırır.
Çalıştırma (depo kök klasöründen):  python ornekler/bva106/hive/hql_spark_ile_calistir.py
"""

import tempfile
from pathlib import Path

from pyspark.sql import SparkSession

yerel = Path("ornekler/bva106/veri_buyuk/olaylar").resolve().as_uri()
hql = Path("ornekler/bva106/hive/il_ozeti.hql").read_text(encoding="utf-8").replace("/veri/olaylar", yerel)
ifadeler = [s.strip() for s in "\n".join(
    satir for satir in hql.splitlines() if not satir.strip().startswith("--")).split(";") if s.strip()]

depo = tempfile.mkdtemp(prefix="bva106_hive_")
spark = (SparkSession.builder.appName("BVA106-hive").master("local[*]")
         .config("spark.sql.warehouse.dir", depo)
         .config("javax.jdo.option.ConnectionURL", f"jdbc:derby:;databaseName={depo}/metastore_db;create=true")
         .enableHiveSupport().getOrCreate())
spark.sparkContext.setLogLevel("ERROR")
for ifade in ifadeler[:-1]:
    spark.sql(ifade)
spark.sql(ifadeler[-1]).show(truncate=False)
spark.stop()
