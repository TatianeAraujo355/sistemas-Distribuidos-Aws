#!/usr/bin/env python3
import sys
import csv
from datetime import datetime

sys.stdin.reconfigure(encoding="latin1")
sys.stdout.reconfigure(encoding="utf-8")

DATA_INICIO = datetime(2010, 12, 1)
DATA_FIM = datetime(2011, 12, 9, 23, 59, 59)

reader = csv.reader(sys.stdin)

for row in reader:
    if len(row) != 8:
        continue

    # limpa BOM e espaços
    row = [col.replace("\ufeff", "").strip() for col in row]

    invoice_no, stock_code, description, quantity, invoice_date, unit_price, customer_id, country = row

    # ignora cabeçalho
    if invoice_no == "InvoiceNo":
        continue

    # ignora cancelamentos/devoluções
    if invoice_no.startswith("C"):
        continue

    try:
        data = datetime.strptime(invoice_date, "%Y-%m-%d %H:%M:%S")
        qty = float(quantity)
        price = float(unit_price)
    except ValueError:
        continue

    # ignora registros inválidos para faturamento
    if qty <= 0 or price <= 0:
        continue

    if DATA_INICIO <= data <= DATA_FIM:
        revenue = qty * price
        print(f"{country}\t{revenue}")