
import sys

sys.stdin.reconfigure(encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")

current_country = None
total_revenue = 0.0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    try:
        country, revenue = line.split("\t", 1)
        country = country.replace("\ufeff", "").strip()
        revenue = float(revenue)
    except ValueError:
        continue

    if current_country == country:
        total_revenue += revenue
    else:
        if current_country is not None:
            print(f"{current_country}\t{total_revenue:.2f}")
        current_country = country
        total_revenue = revenue

if current_country is not None:
    print(f"{current_country}\t{total_revenue:.2f}")