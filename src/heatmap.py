import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
plt.rcParams['font.family']='Liberation Sans'


binary_cmap = ListedColormap(['#FF6B35','#2E8B8B'])
# Load data 
df =pd.read_csv('data/raw/scores.csv')
# Define KPI Columns

social_kpis=['gender_wage_pct', 'contract_safety', 
            'payable_days', 'human_rights_training']

governance_kpis=['data_breach', 'sia_conducted',
            'rehab_resettlement', 'tier2_wages_pct']

environmental_kpis=['water_discharge', 'waste_intensity', 
            'scope3_emission']

kpi_cols = social_kpis + governance_kpis+environmental_kpis


#Sort by sector so companies are grouped visually

df=df.sort_values('Sector')
# Set Comapany name as index
df=df.set_index('Company')
# Keep only KPI columns
heatmap_data=df[kpi_cols]
heatmap_data=heatmap_data.astype(float)


# Create mask for NA cells
mask=heatmap_data.isnull()

# Create  canvas
fig,ax=plt.subplots(figsize=(22,30))
ax.set_facecolor('#d3d3d3')

# Layer 1 - draw gray on NA cells
sns.heatmap(
heatmap_data,
mask=~mask,
cmap='Greys',
vmin=0,
vmax=1,
alpha=0.8,
cbar=False,
ax=ax
)

# Layer 2 - draw coloured heatmap on scored cells

sns.heatmap(
heatmap_data,
mask=mask,
cmap=binary_cmap,
vmin=0,
vmax=1,
linewidths=0.8,
linecolor='white',
cbar=False,
ax=ax
)

# Add vertical lines to separate the three KPI categories
ax.axvline(x=4,color='white',linewidth=3)
ax.axvline(x=8,color='white',linewidth=3)

# Add category labels inside the heatmap at the top
categories = [
    ('SOCIAL',        0,  4),
    ('GOVERNANCE',    4,  8),
    ('ENVIRONMENTAL', 8, 11),
]

for label, x_start, x_end in categories:
    mid_axes = (x_start + x_end) / 2.0 / 11.0
    ax.text(mid_axes, 1.01, label,
            transform=ax.transAxes,
            ha='center', va='bottom',
            fontsize=12, fontweight='bold', color='white',
            bbox=dict(boxstyle='round,pad=0.4', facecolor='#2E8B8B', alpha=0.9),
            clip_on=False)


#Add manual two item legend
legend_items=[
Patch(facecolor='#2E8B8B',label='Authentic Disclosure'),
Patch(facecolor='#FF6B35',label='Evasion or Manipulated')
]

ax.legend(handles=legend_items,loc='upper left',
bbox_to_anchor=(1.02,1.0),fontsize=12,title='Disclosure',framealpha=1.0)




# Add title and labels
plt.title('BRSR Disclosure Quality Heatmap - Nifty 50 Companies',
fontsize=20,pad=50)
plt.xlabel('KPI Indicators',fontsize=15)
plt.ylabel('Company',fontsize=15)
kpi_labels = {
    'gender_wage_pct':       'Gender Wage Gap',
    'contract_safety':       'Safety Related Incidents',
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
ax.set_xticklabels([kpi_labels[c] for c in kpi_cols], rotation=45, ha='right', fontsize=13)
ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=13)

fig.subplots_adjust(right=0.82)

# Save the figure
plt.savefig('figures/heatmap.png',dpi=150,bbox_inches='tight')
print("heatmap saved to figures/heatmap.png")

plt.savefig('figures/brsr_heatmap_final.png',dpi=300,bbox_inches='tight')
print("Final heatmap saved to figures/brsr_heatmap_final.png")

plt.savefig('figures/brsr_heatmap_final.pdf',bbox_inches='tight')
print("Final heatmap saved to figures/brsr_heatmap_final.pdf")
