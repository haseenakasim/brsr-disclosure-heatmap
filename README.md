# BRSR Disclosure Quality Heatmap - Nifty 50 Companies

## Project Overview
This project analyzes the quality of BRSR disclosures across Nifty 50 companies. The output is a heatmap visualizing which companies and sectors are genuinely transparent versus those providing vague or missing data.

## Research Question
Do Nifty 50 companies meaningfully disclose ESG data as mandated under SEBI BRSR framework, or do they comply in form while avoiding substance?

## KPI Framework - 11 Indicators

### Environmental - 3 indicators
1. Water discharge  - P6 Q4 - Essential + Core
2. Waste management - P6 Q4 - Essential + Core
3. Scope 3 emissions - P6 Q2 - Leadership

### Social - 4 indicators
4. Number of days of accounts payable - P1 Q8 - Essential + Core
5. Gross wages paid to females as % of total wages paid by the entity - P5 Q3b - Essential + Core
6. Details of safety-related incidents - P3 Q11 - Essential + Core
7. Human rights training per cent - P5 Q1 - Essential

### Governance - 4 Indicators
8. Details of Social Impact Assessment of projects - P8 Q1 - Essential
9. Information on rehabilitation and resettlement - P8 Q2 - Essential
10. Job creation in smaller towns - P8 Q5 - Essential + Core
11. Information relating to data breaches - P9 Q7 - Essential + Core

## KPI Selection Criteria
1. SEBI mandate - All Essential indicators are mandatory under BRSR (SEBI circular May 2021, effective FY2022-23 for top 1000 listed companies).
2. BRSR Core overlap - 7 of 11 KPIs are part of BRSR Core (SEBI circular 2023), requiring third-party assurance for top 150 listed companies.
Governance indicators were excluded due to near-zero variation among large listed companies. Scope 3 was retained to test whether voluntary disclosure ambition correlates with Essential indicator quality.

## Scoring Methodology
Each company is scored 0 to 1 per KPI:
- 1 means authentic disclosure — the company provides the exact quantitative data requested by the BRSR format for the entire reporting entity
- 0 means evasion — the company evades the requirement. Evasion can take different forms: data is missing entirely, use of narrative text instead of a hard number, claim of ‘Not Applicable’ to bypass the metric, or manipulation of the data (e.g. footnote states a changed formula or restricted reporting boundary)
- 

## Data Source
Annual reports FY2023-24 of Nifty 50 companies, sourced from BSE/NSE filings. BRSR section reviewed directly.

## Companies Covered
50 companies across sectors, scored alphabetically.

## Output
- data/raw/scores.csv
- data/processed/
- figures/
- notebooks/

![Company by KPI disclosure heatmap](figures/brsr_heatmap_final.png)

![Sector-wise disclosure rates bar chart](figures/sector_disclosure_rates.png)

![E vs S vs G disclosure rate by sector chart](figures/esg_breakdown_by_sector.png)

![Disclosure rate per KPI bar chart](figures/kpi_disclosure_rates.png)

![BRSR disclosure score lollipop chart ranking all companies](figures/company_ranking.png)
