#!/usr/bin/env bash
# BVA203 · Google Cloud: Parquet dosyalarını Cloud Storage'a yükleme ve BigQuery veri kümesi oluşturma
# test: atla  (Google Cloud hesabı ve gcloud CLI gerektirir: gcloud init)
set -euo pipefail
KOVA="karadeniz-olaylar-ADINIZ"
BOLGE="europe-west3"                     # Frankfurt; BigQuery veri kümesi de aynı bölgede olmalı

gcloud storage buckets create "gs://${KOVA}" --location="${BOLGE}"
gcloud storage cp -r ornekler/bva106/veri_buyuk/olaylar "gs://${KOVA}/"
bq --location="${BOLGE}" mk --dataset karadeniz
