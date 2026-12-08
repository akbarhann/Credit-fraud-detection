#!/usr/bin/env python3
# mapper: membaca baris csv transaksi dan mengeluarkan kategori -> (jml_trx, jml_fraud, kerugian)
import csv
import sys

tulis = sys.stdout.write

for kol in csv.reader(sys.stdin):
    # melewati header dan baris yang jumlah kolomnya tidak lengkap
    if len(kol) != 23 or kol[1] == "trans_date_trans_time":
        continue

    # mengambil kolom category, amt, dan is_fraud
    try:
        kategori = kol[4]
        amt = float(kol[5])
        fraud = int(kol[22])
    except ValueError:
        continue

    # nilai kerugian hanya dihitung untuk transaksi fraud
    kerugian = amt if fraud == 1 else 0.0
    tulis(f"{kategori}\t1\t{fraud}\t{kerugian:.2f}\n")
