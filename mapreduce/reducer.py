#!/usr/bin/env python3
# reducer: menghitung total transaksi, fraud, persentase fraud, dan total kerugian per kategori
# format output: category  jml_trx  jml_fraud  persen_fraud  total_kerugian
import sys

tulis = sys.stdout.write
kat_aktif = None
jml_trx = jml_fraud = 0
kerugian = 0.0


def tulis_hasil():
    persen = round(jml_fraud / jml_trx * 100, 2)
    tulis(f"{kat_aktif}\t{jml_trx}\t{jml_fraud}\t{persen}\t{kerugian:.2f}\n")


for baris in sys.stdin:
    kategori, trx, fraud, rugi = baris.rstrip("\n").split("\t")

    # input sudah terurut per kategori, jadi tulis hasil saat kategori berganti
    if kategori != kat_aktif:
        if kat_aktif is not None:
            tulis_hasil()
        kat_aktif = kategori
        jml_trx = jml_fraud = 0
        kerugian = 0.0

    jml_trx += int(trx)
    jml_fraud += int(fraud)
    kerugian += float(rugi)

if kat_aktif is not None:
    tulis_hasil()
