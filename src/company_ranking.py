import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

plt.rcParams['font.family'] = 'Liberation Sans'

df = pd.read_csv('data/raw/scores.csv')

kpi_cols = [
    'gender_wage_pct', 'contract_safety', 'payable_days', 'human_rights_training',
    'data_breach', 'sia_conducted', 'rehab_resettlement', 'tier2_wages_pct',
    'water_discharge', 'waste_intensity', 'scope3_emission'
]

df['total_score'] = df[kpi_cols].sum(axis=1)
df_sorted = df.sort_values('total_score').reset_index(drop=True)

avg = df['total_score'].mean()

colors = ['#2E8B8B' if s >= avg else '#FF6B35' for s in df_sorted['total_score']]

fig, ax = plt.subplots(figsize=(10, 14))

for i, (_, row) in enumerate(df_sorted.iterrows()):
    ax.hlines(y=i, xmin=0, xmax=row['total_score'],
              color=colors[i], linewidth=1.5, alpha=0.7)
    ax.plot(row['total_score'], i, 'o',
            color=colors[i], markersize=8, zorder=3)

ax.set_yticks(range(len(df_sorted)))
ax.set_yticklabels(df_sorted['Company'], fontsize=9)
ax.set_xlabel('Disclosure Score (out of 11 KPIs)', fontsize=11)
ax.set_title('BRSR Disclosure Score — Nifty 50 Companies\nFY2023-24 | 11 KPIs',
             fontsize=13, pad=15)

ax.axvline(x=avg, color='gray', linestyle='--', linewidth=1.2)
ax.text(avg + 0.05, len(df_sorted) - 1,
        f'Avg: {avg:.1f}', color='gray', fontsize=9, va='top')

ax.set_xlim(0, 12)
ax.set_xticks(range(0, 12))
ax.grid(axis='x', linestyle=':', alpha=0.4)
ax.set_facecolor('#f9f9f9')
fig.patch.set_facecolor('white')

above = mpatches.Patch(color='#2E8B8B', label=f'At or above average ({avg:.1f})')
below = mpatches.Patch(color='#FF6B35', label=f'Below average ({avg:.1f})')
ax.legend(handles=[above, below], fontsize=9, loc='lower right')

plt.tight_layout()
plt.savefig('figures/company_ranking.png', dpi=150, bbox_inches='tight')
print("Saved figures/company_ranking.png")
