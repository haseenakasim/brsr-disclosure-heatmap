import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.family'] = 'Liberation Sans'

df = pd.read_csv('data/raw/scores.csv')

social_cols = ['gender_wage_pct', 'contract_safety', 'payable_days', 'human_rights_training']
governance_cols = ['data_breach', 'sia_conducted', 'rehab_resettlement', 'tier2_wages_pct']
env_cols = ['water_discharge', 'waste_intensity', 'scope3_emission']

df['Social'] = df[social_cols].mean(axis=1)
df['Governance'] = df[governance_cols].mean(axis=1)
df['Environmental'] = df[env_cols].mean(axis=1)

sector_esg = df.groupby('Sector')[['Environmental', 'Social', 'Governance']].mean()
sector_esg = sector_esg.sort_values('Social')

fig, ax = plt.subplots(figsize=(11, 7))

x = np.arange(len(sector_esg))
width = 0.25

bars_e = ax.bar(x - width, sector_esg['Environmental'], width,
                label='Environmental', color='#2E8B8B', edgecolor='white')
bars_s = ax.bar(x,            sector_esg['Social'],        width,
                label='Social',         color='#E8A838', edgecolor='white')
bars_g = ax.bar(x + width,    sector_esg['Governance'],    width,
                label='Governance',     color='#C25B56', edgecolor='white')

ax.set_xticks(x)
ax.set_xticklabels(sector_esg.index, rotation=35, ha='right', fontsize=9)
ax.set_ylabel('Average Disclosure Rate', fontsize=11)
ax.set_title('E vs S vs G Disclosure Rate by Sector — Nifty 50\nFY2023-24 | 11 KPIs across 3 categories',
             fontsize=13, pad=12)

ax.axhline(y=0.8, color='gray', linestyle='--', linewidth=1.2)
ax.text(len(sector_esg) - 0.5, 0.81, '0.8 threshold',
        color='gray', fontsize=8, ha='right')

ax.set_ylim(0, 1.1)
ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_yticklabels(['0%', '20%', '40%', '60%', '80%', '100%'])
ax.grid(axis='y', linestyle=':', alpha=0.4)
ax.set_facecolor('#f9f9f9')
fig.patch.set_facecolor('white')

ax.legend(fontsize=10, loc='upper left')

plt.tight_layout()
plt.savefig('figures/esg_breakdown_by_sector.png', dpi=150, bbox_inches='tight')
print("Saved figures/esg_breakdown_by_sector.png")
