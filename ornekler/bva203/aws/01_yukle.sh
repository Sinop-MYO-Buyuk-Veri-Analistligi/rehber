#!/usr/bin/env bash
# BVA203 · AWS: Parquet dosyalarını Amazon S3'e yükleme
# test: atla  (AWS hesabı ve yapılandırılmış AWS CLI gerektirir: aws configure)
set -euo pipefail
KOVA="karadeniz-olaylar-ADINIZ"          # Kova adları tüm dünyada benzersiz olmalıdır
BOLGE="eu-central-1"                     # Frankfurt; Türkiye'ye yakın bir bölge seçin

aws s3 mb "s3://${KOVA}" --region "${BOLGE}"
aws s3 cp ornekler/bva106/veri_buyuk/olaylar "s3://${KOVA}/olaylar/" --recursive
aws s3 ls "s3://${KOVA}/olaylar/" --recursive --human-readable --summarize | tail -3
# Athena sorgu sonuçları için ayrı bir klasör: Athena konsolu > Settings > Query result location
