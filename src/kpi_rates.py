import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

plt.rcParams['font.family'] = 'Liberation Sans'

df = pd.read_csv('data/raw/scores.csv')

kpi_labels = {
    'gender_wage_pct':       'Gender Wage Gap',
    'contract_safety':       'Safety Incidents',
    'payable_days':          'Payable Days',
    'human_rights_training': 'Human Rights Training',
    'data_breach':           'Data Breach',
    'sia_conducted':         'Social Impact Assessment',
    'rehab_resettlement':    'Rehab & Resettlement',
    'tier2_wages_pct':       'Tier-2 Wages',
    'water_discharge':       'Water Discharge',
    'waste_intensity':       'Waste Intensity',
    'scope3_emission':       'Scope 3 Emissions',
}

kpi_category = {
    'gender_wage_pct':       'Social',
    'contract_safety':       'Social',
    'payable_days':          'Social',
    'human_rights_training': 'Social',
    'data_breach':           'Governance',
    'sia_conducted':         'Governance',
    'rehab_resettlement':    'Governance',
    'tier2_wages_pct':       'Governance',
    'water_discharge':       'Environmental',
    'waste_intensity':       'Environmental',
    'scope3_emission':       'Environmental',
}

category_colors = {
    'Environmental': '#2E8B8B',
    'Social':        '#E8A838',
    'Governance':    '#C25B56',
}

kpi_cols = list(kpi_labels.keys())
rates = df[kpi_cols].mean().rename(kpi_labels).sort_values()

bar_colors = [category_colors[kpi_category[k]] for k in rates.index.map(
    {v: k for k, v in kpi_labels.items()}
)]

fig, ax = plt.subplots(figsize=(10, 7))

bars = ax.barh(rates.index, rates.values,
               color=bar_colors, edgecolor='white', height=0.6)

for bar, val in zip(bars, rates.values):
    ax.text(val + 0.01, bar.get_y() + bar.get_height() / 2,
            f'{val:.0%}', va='center', fontsize=9)

ax.axvline(x=0.8, color='gray', linestyle='--', linewidth=1.2)
ax.text(0.81, -0.6, '0.8 threshold', color='gray', fontsize=8)

ax.set_xlabel('Disclosure Rate (across 50 companies)', fontsize=11)
ax.set_title('Disclosure Rate per KPI — Nifty 50\nFY2023-24 | Worst to Best',
             fontsize=13, pad=12)
ax.set_xlim(0, 1.15)
ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_xticklabels(['0%', '20%', '40%', '60%', '80%', '100%'])
ax.grid(axis='x', linestyle=':', alpha=0.4)
ax.set_facecolor('#f9f9f9')
fig.patch.set_facecolor('white')

legend_handles = [mpatches.Patch(color=c, label=cat)
                  for cat, c in category_colors.items()]
ax.legend(handles=legend_handles, fontsize=9, loc='lower right')

plt.tight_layout()
plt.savefig('figures/kpi_disclosure_rates.png', dpi=150, bbox_inches='tight')
print("Saved figures/kpi_disclosure_rates.png")
