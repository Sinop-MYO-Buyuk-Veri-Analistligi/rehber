#!/usr/bin/env bash
# BVA203 · Microsoft Azure: Parquet dosyalarını Azure Data Lake Storage Gen2'ye yükleme
# test: atla  (Azure hesabı ve Azure CLI gerektirir: az login)
set -euo pipefail
GRUP="rg-karadeniz"
HESAP="karadenizolaylarADINIZ"           # 3-24 karakter, yalnızca küçük harf ve rakam
BOLGE="westeurope"

az group create --name "${GRUP}" --location "${BOLGE}"
# --hns true: hiyerarşik ad alanı = Data Lake Storage Gen2 (klasör yapısı ve büyük veri araçlarıyla uyum)
az storage account create --name "${HESAP}" --resource-group "${GRUP}" --location "${BOLGE}" \
   --sku Standard_LRS --kind StorageV2 --hns true
az storage container create --name veri --account-name "${HESAP}" --auth-mode login
az storage blob upload-batch --destination veri --destination-path olaylar \
   --source ornekler/bva106/veri_buyuk/olaylar --account-name "${HESAP}" --auth-mode login
