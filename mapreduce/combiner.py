#!/usr/bin/env python3
# combiner: menjumlahkan hasil mapper per kategori di sisi map agar data shuffle lebih kecil
import sys

tulis = sys.stdout.write
kat_aktif = None
jml_trx = jml_fraud = 0
kerugian = 0.0

for baris in sys.stdin:
    kategori, trx, fraud, rugi = baris.rstrip("\n").split("\t")

    # input sudah terurut per kategori, jadi tulis ringkasan saat kategori berganti
    if kategori != kat_aktif:
        if kat_aktif is not None:
            tulis(f"{kat_aktif}\t{jml_trx}\t{jml_fraud}\t{kerugian:.2f}\n")
        kat_aktif = kategori
        jml_trx = jml_fraud = 0
        kerugian = 0.0

    jml_trx += int(trx)
    jml_fraud += int(fraud)
    kerugian += float(rugi)

if kat_aktif is not None:
    tulis(f"{kat_aktif}\t{jml_trx}\t{jml_fraud}\t{kerugian:.2f}\n")
