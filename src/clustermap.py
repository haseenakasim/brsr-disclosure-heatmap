import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('data/raw/scores.csv')

kpi_cols = ['gender_wage_pct','contract_safety','payable_days',
            'human_rights_training','data_breach','sia_conducted',
            'rehab_resettlement','tier2_wages_pct',
            'water_discharge','waste_intensity','scope3_emission']

df = df.set_index('Company')
heatmap_data = df[kpi_cols].astype(float)

g = sns.clustermap(
    heatmap_data,
    col_cluster=True,
    row_cluster=True,
    cmap='YlOrRd_r',
    figsize=(16, 20),
    linewidths=1.5,
    linecolor='#cccccc',
    cbar_pos=(0.02, 0.8, 0.03, 0.15)
)

g.ax_heatmap.set_ylabel('')
g.ax_heatmap.set_xlabel('')

g.fig.suptitle('BRSR KPI Clustering — Which KPIs Are Disclosed Together?',
               fontsize=16, y=1.01)

plt.savefig('figures/heatmap_v2_clustered_kpis.png', dpi=150, bbox_inches='tight')
print("Saved figures/heatmap_v2_clustered_kpis.png")
