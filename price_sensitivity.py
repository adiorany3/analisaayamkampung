"""
Helper functions untuk analisis sensitivitas harga dan BEP
"""
import numpy as np
import pandas as pd

def calculate_bep_price(allocated_fixed_cost: float,
                       variable_cost_per_bird: float,
                       manure_revenue_per_bird: float,
                       final_weight_kg: float,
                       survival_rate: float,
                       jumlah_awal: int) -> float:
    """
    Menghitung harga jual minimum per kg untuk mencapai BEP.
    
    Args:
        allocated_fixed_cost: Biaya tetap yang dialokasikan ke batch ini
        variable_cost_per_bird: Total biaya variabel per ekor
        manure_revenue_per_bird: Pendapatan dari kotoran per ekor
        final_weight_kg: Berat final per ekor (kg)
        survival_rate: Tingkat survival (0-1)
        jumlah_awal: Jumlah DOC awal
    
    Returns:
        float: Harga BEP per kg
    """
    # At BEP: TR = TC
    # (price * final_weight * survival * jumlah + manure * jumlah) = (VC * jumlah + FC)
    # Solve for price:
    # price = (FC/jumlah + VC - manure_rev) / (final_weight * survival)
    return (allocated_fixed_cost/jumlah_awal + variable_cost_per_bird - manure_revenue_per_bird) / (final_weight_kg * survival_rate)

def calculate_price_sensitivity(base_price: float,
                             variation_range: tuple = (-0.3, 0.3),
                             num_points: int = 25) -> np.ndarray:
    """
    Generate array of prices for sensitivity analysis.
    
    Args:
        base_price: Current selling price
        variation_range: Tuple of (min_factor, max_factor) for variation
        num_points: Number of price points to generate
    
    Returns:
        np.ndarray: Array of prices for analysis
    """
    min_factor, max_factor = variation_range
    return np.linspace(base_price * (1 + min_factor), 
                      base_price * (1 + max_factor),
                      num_points)

def analyze_profit_metrics(price_range: np.ndarray,
                         survival_rate: float,
                         final_weight_kg: float,
                         manure_revenue_per_bird: float,
                         variable_cost_per_bird: float,
                         allocated_fixed_cost: float,
                         jumlah_awal: int) -> pd.DataFrame:
    """
    Calculate profit metrics for a range of prices.
    
    Args:
        price_range: Array of prices to analyze
        survival_rate: Survival rate (0-1)
        final_weight_kg: Final weight per bird
        manure_revenue_per_bird: Revenue from manure per bird
        variable_cost_per_bird: Variable cost per bird
        allocated_fixed_cost: Fixed cost allocated to this batch
        jumlah_awal: Number of starting birds
    
    Returns:
        pd.DataFrame with columns:
        - Harga (Rp/kg)
        - Laba Total (Rp)
        - BEP (ekor)
        - ROI (%)
    """
    results = []
    
    for price in price_range:
        # Calculate metrics
        rev_per_bird = survival_rate * final_weight_kg * price + manure_revenue_per_bird
        profit_per_bird = rev_per_bird - variable_cost_per_bird
        total_profit = profit_per_bird * jumlah_awal - allocated_fixed_cost
        
        # Calculate BEP birds
        if profit_per_bird > 0:
            bep_birds = np.ceil(allocated_fixed_cost / profit_per_bird)
        else:
            bep_birds = float('inf')
            
        # Calculate ROI
        total_cost = variable_cost_per_bird * jumlah_awal + allocated_fixed_cost
        roi = (total_profit / total_cost * 100) if total_cost > 0 else float('inf')
        
        results.append({
            'Harga (Rp/kg)': price,
            'Laba Total (Rp)': total_profit,
            'BEP (ekor)': min(bep_birds, 1000),  # Cap at 1000 for visualization
            'ROI (%)': roi
        })
    
    return pd.DataFrame(results)

def find_critical_prices(price_points_df: pd.DataFrame,
                        target_roi: float = 20.0) -> dict:
    """
    Find critical price points from analysis results.
    
    Args:
        price_points_df: DataFrame from analyze_profit_metrics
        target_roi: Target ROI percentage
    
    Returns:
        dict with keys:
        - min_profitable_price: Minimum price for positive profit
        - target_roi_price: Minimum price for target ROI
    """
    min_profitable_price = price_points_df[price_points_df['Laba Total (Rp)'] > 0]['Harga (Rp/kg)'].min()
    target_roi_price = price_points_df[price_points_df['ROI (%)'] > target_roi]['Harga (Rp/kg)'].min()
    
    return {
        'min_profitable_price': min_profitable_price,
        'target_roi_price': target_roi_price
    }

def get_price_recommendation(current_price: float,
                           bep_price: float,
                           target_roi_price: float) -> tuple:
    """
    Generate price recommendation based on current price vs critical points.
    
    Args:
        current_price: Current selling price
        bep_price: Break-even price
        target_roi_price: Price needed for target ROI
    
    Returns:
        tuple: (status, message)
        status: 'error', 'warning', or 'success'
        message: Recommendation text
    """
    if current_price < bep_price:
        return ('error', 
                f'⚠️ Harga saat ini (Rp{current_price:,}/kg) di bawah BEP. '
                f'Pertimbangkan kenaikan minimal Rp{(bep_price - current_price):,.0f}/kg '
                f'untuk mencapai titik impas.')
    elif current_price < target_roi_price:
        return ('warning',
                f'⚠️ Harga saat ini menghasilkan ROI di bawah target 20%. '
                f'Pertimbangkan kenaikan ke Rp{target_roi_price:,.0f}/kg untuk mencapai target ROI.')
    else:
        return ('success',
                '✅ Harga saat ini sudah di atas target ROI 20%. '
                'Fokus pada efisiensi biaya untuk meningkatkan margin.')