# Task E — Summary & Visualization (Integrated)

**Data source:** `data/02-processed/outages_final_clean.csv`  
**Shape:** 1360 rows × 9 columns  

---

## Research Question
Are average power outage durations longer in U.S. states with lower per-capita GDP levels or higher shares of rural population, even controlling for weather severity and event-specific factors?

---

## Key Visualizations and Insights

### Outage Duration vs Per-Capita GDP
![Outage Duration vs GDP](visualizations/duration_vs_gdp.png)

States with lower per-capita GDP (`PC.REALGSP.STATE`) tend to have longer outage durations, suggesting limited investment in grid modernization and slower recovery capabilities.

---

### Outage Duration vs Rural Population Density
![Outage Duration vs Rural Population](visualizations/duration_vs_rural_density.png)

Outage durations are generally longer in areas with higher rural population density (`POPDEN_RURAL`), supporting the hypothesis that dispersed customers increase restoration time.

---

### Correlation Among Key Variables
![Correlation Heatmap](visualizations/key_variable_correlation.png)

- `OUTAGE.DURATION` is negatively correlated with both `PC.REALGSP.STATE` and `POPPCT_URBAN`, indicating that wealthier and more urbanized states recover faster.  
- These results align with the team's hypothesis linking socio-economic capacity and rurality to grid resilience.

---

## Summary
- Most numeric variables are right-skewed.  
- Missingness remains below 5%.  
- Annual trends show outages becoming more frequent or longer in recent years.  
- Economic and demographic context strongly influence outage duration.

---

## Next Steps
- Apply log-transform to skewed duration variables before modeling.  
- Include weather severity (`ANOMALY.LEVEL`, `OUTAGE.CAUSE`) as control variables.  
- Build regression models (Task F) to test socio-economic effects statistically.

Generated automatically by Member E’s integrated summary script.
