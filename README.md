# Power Outage Duration in the U.S.: Do Economics and Geography Matter?

A data science project analyzing 1,360 major power outage events across the continental U.S. (2000–2016) to test whether state-level GDP per capita and rural population share predict outage duration, after controlling for event cause and weather severity.

> COGS 108 Final Project · UC San Diego · Fall 2025 · Group 010 (5 members)
> 📺 [Project video walkthrough](https://youtu.be/4ZmXea40o5g?si=JhjM_aFLQObr1KM8)

---

## Research Question

Are average power outage durations longer in U.S. states with lower per-capita GDP or higher shares of rural population, even after controlling for weather severity and event-specific factors?

## Dataset

**Purdue LASCI Major Power Outage Risks dataset** — state-level records of all major outages affecting ≥50,000 customers or causing ≥300 MW unplanned firm load loss, with 55 variables covering weather, economic, and geographic context.

## Methods

- **EDA** on duration, customers affected, demand loss, cause categories, and climate categories — including missingness analysis (DEMAND.LOSS.MW had ~79% missing, so OUTAGE.DURATION was chosen as the primary outcome)
- **Log transformation** to handle the heavy right-skew of duration
- **OLS regression** progressively adding GDP, urbanization, climate anomaly, and one-hot encoded cause categories
- **Random Forest Regressor** (400 trees) to capture nonlinear interactions and rank feature importance
- **PCA** to check multicollinearity among socioeconomic variables

## Key Findings

1. **Event cause dominates.** Severe weather alone accounts for ~61% of feature importance in the Random Forest model. Cause type matters far more than where the outage happens.
2. **Socioeconomic effects are real but modest.** After controlling for cause, lower-GDP and more rural states still experience 20–50% longer median outages — confirming the hypothesis directionally, but with smaller magnitude than expected.
3. **Linear vs. nonlinear:** OLS with cause-category controls (R² ≈ 0.51) slightly outperformed Random Forest (R² ≈ 0.46), suggesting the relationships are largely additive rather than driven by complex interactions.
4. **Implication:** Investments in physical grid resilience against weather hazards likely yield larger gains than addressing state-level economic disparities alone — though equity considerations remain important.

## Repository Structure

```
├── 00-ProjectProposal.ipynb     Initial proposal and hypothesis
├── 01-DataCheckpoint.ipynb      Data acquisition and cleaning
├── 02-EDACheckpoint.ipynb       Exploratory data analysis
├── 03-FinalProject.ipynb        ⭐ Full analysis, modeling, and discussion
├── data/                        Raw and processed outage data
├── modules/                     Reusable Python helpers (eda_utils, get_data)
└── results/                     Saved model outputs and figures
```

## Tech Stack

Python · pandas · NumPy · scikit-learn · statsmodels · matplotlib · seaborn · Jupyter

## Team & My Contributions

This was a 5-person group project. Full author contributions are documented in `03-FinalProject.ipynb`. My role (**Elon Mei**) covered:

- Data curation and preprocessing
- Methodology design for the regression and Random Forest pipelines
- Programming and statistical analysis
- Writing of the original draft

## Acknowledgments

Dataset: Mukherjee, S., Nateghi, R., & Hastak, M. (2018). *A multi-hazard approach to assess severe weather-induced major power outage risks in the U.S.* Purdue LASCI.

This is a public mirror of a private course repository, shared for portfolio purposes with the consent of the team.
