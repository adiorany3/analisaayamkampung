#!/usr/bin/env python3
"""Simulasikan BEP (jumlah starter) untuk variasi lama pemeliharaan (periode_hari).

Output: cetak tabel ke terminal dan simpan `bep_by_period.csv` di working directory.
"""
import csv
from bep_calculator import simulate_bep_over_periods


def main():
    # Default parameters (bisa disesuaikan)
    periode_range = range(30, 121, 5)  # 30,35,...,120 hari
    fixed_costs_allocated = 5000000 / 10.0  # contoh: biaya kandang 5 juta alokasi 10 siklus
    harga_pullet = 15000.0
    feed_g_per_day = 55.0
    feed_price_per_kg = 10000.0
    biaya_ovk_per_bird = 5000.0
    biaya_lain_per_bird = 2000.0
    final_weight_kg = 0.9
    mortality_rate_pct = 5.0
    harga_jual_per_kg = 35000.0
    manure_kg_per_bird_per_day = 0.04
    manure_price_per_kg = 500.0

    rows = simulate_bep_over_periods(
        periode_range=periode_range,
        fixed_costs_allocated=fixed_costs_allocated,
        harga_pullet=harga_pullet,
        feed_g_per_day=feed_g_per_day,
        feed_price_per_kg=feed_price_per_kg,
        biaya_ovk_per_bird=biaya_ovk_per_bird,
        biaya_lain_per_bird=biaya_lain_per_bird,
        final_weight_kg=final_weight_kg,
        mortality_rate_pct=mortality_rate_pct,
        harga_jual_per_kg=harga_jual_per_kg,
        manure_kg_per_bird_per_day=manure_kg_per_bird_per_day,
        manure_price_per_kg=manure_price_per_kg,
    )

    # Write CSV
    csv_file = 'bep_by_period.csv'
    with open(csv_file, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['periode_hari', 'feed_kg_per_bird', 'variable_cost_per_bird', 'expected_revenue_per_started_bird', 'bep_started_birds'])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)

    # Print simple table
    print(f"Simulasi BEP tersimpan di: {csv_file}\n")
    print("Periode(d) | Feed(kg) | VarCost(Rp) | ExpRev(Rp) | BEP_starters")
    print("-----------------------------------------------------------------")
    for r in rows:
        bep = r['bep_started_birds']
        bep_str = 'INF' if not (isinstance(bep, (int, float)) and float(bep) != float('inf')) and bep == float('inf') else (str(int(bep)) if (isinstance(bep, (int, float)) and float(bep) != float('inf')) else ('INF' if bep == float('inf') else str(bep)))
        # simplify format
        print(f"{r['periode_hari']:>9} | {r['feed_kg_per_bird']:>8.3f} | {r['variable_cost_per_bird']:>11.0f} | {r['expected_revenue_per_started_bird']:>10.0f} | {bep_str}")


if __name__ == '__main__':
    main()
