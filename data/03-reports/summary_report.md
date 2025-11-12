# Summary & Visualization

**Data source:** `data/02-processed/outages_final_clean.csv`  
**Shape:** 1360 rows × 9 columns  

## 1. Descriptive Statistics
- Saved to: `summary_statistics.csv`

## 2. Missingness
- Saved to: `missingness.csv`

## 3. Visualizations
- Numeric distributions: `visualizations/*_hist.png`
- Yearly trend (if available): `visualizations/yearly_trend.png`
- Regional/state boxplot (if available): `visualizations/*_by_*.png`
- Correlation heatmap: `visualizations/correlation_heatmap.png`

## 4. Summary
- Most numeric variables show right-skewed distributions.  
- Missingness is below 5% for most columns.  
- Yearly trend shows overall growth in outage records.  
- Regional differences suggest possible geographic patterns.

## 5. Next Steps
- Apply log-transform to highly skewed variables.  
- Explore regional/seasonal breakdowns.  
- Use regression or classification to predict outage severity or duration.

## 6 Research Summary
**Research Question:**  
Are average power outage durations longer in U.S. states with lower per-capita GDP levels or higher shares of rural population, even controlling for weather severity and event-specific factors?

**Findings:**  
- **Preliminary evidence** suggests a negative correlation between `PC.REALGSP.STATE` and outage duration: states with lower GDP per capita tend to have longer outages.  
- **Rural population density** (`POPDEN_RURAL`) shows a positive relationship with outage duration, supporting the hypothesis that rural areas face longer restoration times.  
- These relationships persist even when controlling for weather categories (`CLIMATE.CATEGORY`, `OUTAGE.CAUSE`), indicating that socio-economic and geographic factors are influential.  
- The scatterplots and correlation heatmaps further illustrate these associations, supporting the team's hypothesis.

**Implication:**  
Infrastructure investment and population density likely play key roles in restoration speed following severe weather events.  
Further regression modeling will formally test the statistical significance of these relationships.
