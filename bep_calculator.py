#!/usr/bin/env python3
"""
Kalkulator BEP sederhana untuk usaha ayam kampung.

Fitur:
- Input default (contoh) untuk biaya tetap, biaya variabel per ekor, harga jual per ekor, kapasitas.
- Hitung BEP unit dan BEP pendapatan.
- Contoh skenario (optimis/realistis/pesimis).
- Analisis sensitivitas untuk variasi harga dan biaya variabel.

Jalankan: python3 ~/Desktop/bep_calculator.py
"""
import math
from typing import Dict, Tuple


def sum_costs(costs: Dict[str, float]) -> float:
    return sum(costs.values())


def compute_bep_units(fixed_costs: float, price: float, variable_cost: float) -> Tuple[float, float]:
    """Return (bep_units, bep_revenue). If margin <= 0, returns (inf, inf)."""
    margin = price - variable_cost
    if margin <= 0:
        return float('inf'), float('inf')
    bep_units = fixed_costs / margin
    bep_revenue = bep_units * price
    return bep_units, bep_revenue


def compute_expected_revenue_per_started_bird(final_weight_kg: float,
                                              mortality_rate_pct: float,
                                              price_per_kg: float,
                                              manure_kg_per_bird_per_day: float,
                                              manure_price_per_kg: float,
                                              periode_hari: int) -> float:
    """Compute expected revenue attributable to one started bird (average), including manure.

    This treats mortality as reducing the number of birds that reach sale weight.
    """
    survival_ratio = max(0.0, 1.0 - mortality_rate_pct / 100.0)
    revenue_live = survival_ratio * final_weight_kg * price_per_kg
    revenue_manure = manure_kg_per_bird_per_day * periode_hari * manure_price_per_kg
    return revenue_live + revenue_manure


def compute_bep_starting_birds(fixed_costs_allocated: float,
                               expected_revenue_per_started_bird: float,
                               variable_cost_per_started_bird: float) -> float:
    """Return BEP in terms of started birds required to cover allocated fixed costs.

    If contribution margin <= 0, returns float('inf'). Caller may handle presentation.
    """
    contribution = expected_revenue_per_started_bird - variable_cost_per_started_bird
    if contribution <= 0:
        return float('inf')
    return math.ceil(fixed_costs_allocated / contribution)


def simulate_bep_over_periods(
    periode_range: range,
    fixed_costs_allocated: float,
    harga_pullet: float,
    feed_g_per_day: float,
    feed_price_per_kg: float,
    biaya_ovk_per_bird: float,
    biaya_lain_per_bird: float,
    final_weight_kg: float,
    mortality_rate_pct: float,
    harga_jual_per_kg: float,
    manure_kg_per_bird_per_day: float,
    manure_price_per_kg: float,
):
    """Simulate BEP (started birds) for each periode_hari in periode_range.

    Returns list of dicts: [{"periode_hari": int, "bep_started_birds": int|float, "expected_revenue_per_started_bird": float, "variable_cost_per_bird": float}, ...]
    """
    results = []
    for periode_hari in periode_range:
        feed_kg_per_bird = (feed_g_per_day / 1000.0) * periode_hari
        variable_cost_per_bird = harga_pullet + (feed_kg_per_bird * feed_price_per_kg) + biaya_ovk_per_bird + biaya_lain_per_bird
        expected_rev = compute_expected_revenue_per_started_bird(
            final_weight_kg=final_weight_kg,
            mortality_rate_pct=mortality_rate_pct,
            price_per_kg=harga_jual_per_kg,
            manure_kg_per_bird_per_day=manure_kg_per_bird_per_day,
            manure_price_per_kg=manure_price_per_kg,
            periode_hari=periode_hari,
        )
        bep = compute_bep_starting_birds(
            fixed_costs_allocated=fixed_costs_allocated,
            expected_revenue_per_started_bird=expected_rev,
            variable_cost_per_started_bird=variable_cost_per_bird,
        )
        results.append({
            "periode_hari": periode_hari,
            "feed_kg_per_bird": feed_kg_per_bird,
            "variable_cost_per_bird": variable_cost_per_bird,
            "expected_revenue_per_started_bird": expected_rev,
            "bep_started_birds": bep,
        })
    return results


def run_example():
    # Contoh angka (Anda bisa ganti dengan angka nyata)
    fixed_costs = {
        'sewa': 2_000_000,
        'gaji': 3_000_000,
        'listrik': 500_000,
        'lain': 200_000,
    }
    variable_per_unit = {
        'pakan': 15_000,
        'doc': 5_000,
        'obat': 500,
        'tenaga_kerja_per_ekor': 500,
    }
    price_per_unit = 40_000  # harga jual per ekor
    capacity = 1_000  # kapasitas produksi per periode

    total_fixed = sum_costs(fixed_costs)
    total_variable = sum_costs(variable_per_unit)

    bep_units, bep_revenue = compute_bep_units(total_fixed, price_per_unit, total_variable)

    print('\n=== Contoh Input (default) ===')
    print(f'Total biaya tetap: Rp{total_fixed:,.0f}')
    print(f'Biaya variabel per ekor: Rp{total_variable:,.0f}')
    print(f'Harga jual per ekor: Rp{price_per_unit:,.0f}')
    print(f'Kapasitas: {capacity} ekor')

    if bep_units == float('inf'):
        print('\nMargin kontribusi <= 0 (Harga <= Biaya variabel). Tidak mungkin mencapai BEP dengan harga/biaya saat ini.')
    else:
        print('\n--- Hasil BEP ---')
        print(f'BEP (unit): {bep_units:.1f} ekor')
        print(f'BEP (pendapatan): Rp{bep_revenue:,.0f}')
        print(f'Proporsi terhadap kapasitas: {bep_units / capacity * 100:.1f}%')

    # Skenario
    print('\n=== Skenario ===')
    scenarios = {
        'Optimis (harga +10%)': (price_per_unit * 1.10, total_variable),
        'Realistis (harga sama)': (price_per_unit, total_variable),
        'Pesimis (harga -10%)': (price_per_unit * 0.90, total_variable),
        'Hemat pakan (-10% biaya variabel)': (price_per_unit, total_variable * 0.90),
        'Gabungan (harga +5%, biaya var -5%)': (price_per_unit * 1.05, total_variable * 0.95),
    }

    for name, (p, v) in scenarios.items():
        bu, br = compute_bep_units(total_fixed, p, v)
        if bu == float('inf'):
            print(f'{name}: Tidak tercapai (margin <= 0)')
        else:
            print(f"{name}: BEP {bu:.0f} ekor (Rp{br:,.0f}), proporsi kapasitas {bu/capacity*100:.1f}%")


def sensitivity_table(fixed_costs: float, base_price: float, base_variable: float, capacity: int):
    print('\n=== Analisis Sensitivitas (harga ±20%, biaya variabel ±20%) ===')
    price_range = [base_price * (1 + i/100) for i in range(-20, 21, 5)]
    var_range = [base_variable * (1 + i/100) for i in range(-20, 21, 5)]

    # Print header
    header = 'Price\\Var' + ''.join([f' | {int(v):,}' for v in var_range])
    print(header)
    for p in price_range:
        row = [f'{int(p):,}']
        for v in var_range:
            bu, _ = compute_bep_units(fixed_costs, p, v)
            if bu == float('inf') or bu > capacity*10:
                cell = '—'  # not feasible or huge
            else:
                cell = f'{int(bu)}'
            row.append(cell)
        print(' | '.join(row))


def main():
    # Use the same defaults as run_example for demonstration
    fixed_costs = sum_costs({
        'sewa': 2_000_000,
        'gaji': 3_000_000,
        'listrik': 500_000,
        'lain': 200_000,
    })
    variable_per_unit = sum_costs({
        'pakan': 15_000,
        'doc': 5_000,
        'obat': 500,
        'tenaga_kerja_per_ekor': 500,
    })
    price_per_unit = 40_000
    capacity = 1_000

    run_example()
    sensitivity_table(fixed_costs, price_per_unit, variable_per_unit, capacity)


if __name__ == '__main__':
    main()
