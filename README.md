# Power Outage Duration in the U.S.: Do Economics and Geography Matter?

A data science project analyzing 1,360 major power outage events across the U.S. (2000–2016) to test whether state-level GDP per capita and rural population share predict outage duration, after controlling for event cause and weather severity.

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

1. **Event cause dominates.** Outage cause was the strongest predictor of duration. In the Random Forest model, severe weather had the largest permutation importance of any feature (0.61, measured as the drop in held-out R² when that feature is shuffled; it is not a 61% share). Severe weather accounts for 738 of the 1,360 outages analysed.
2. **No reliable socioeconomic effect.** State GDP per capita and urban population share added little once cause was in the model, and the subgroup comparison shows no consistent direction across cause categories. The hypothesis is not confirmed.
3. **Model fit.** The Random Forest explained about 46% of the variance in log duration on a 25% held-out split (R² ≈ 0.46). The OLS figure in the notebook (R² ≈ 0.51) is in-sample and was computed on duplicated rows, so the two numbers cannot be compared. See [Known issues in the notebook](#known-issues-in-the-notebook).
4. **Implication:** Investments in physical grid resilience against weather hazards likely yield larger gains than addressing state-level economic disparities alone — though equity considerations remain important.

## Known issues in the notebook

The notebook is kept as it was submitted for the course. A re-check in December 2026 found the problems below, and the findings above leave out what they affect.

- **Duplicated rows after a merge.** The cell that adds `YEAR` back for the trend plots joins on state and duration, which is not a unique key, so the 1,360 cleaned rows become 1,915 (the cell prints both numbers). The OLS models that follow report 1,915 observations. The Random Forest reloads the cleaned file and uses the 1,360 rows.
- **OLS versus Random Forest.** The OLS R² of 0.51 is in-sample, on the duplicated rows. The Random Forest R² of 0.46 is on a 25% held-out split. The notebook's statement that OLS did slightly better does not follow from these two numbers.
- **"20–50% longer".** The notebook's EDA summary says lower-GDP states have 20–50% longer median outages. No cell computes that range.
- **"0.61".** The severe-weather score is a permutation importance, not a share of total importance.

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

- Final data cleaning in pandas, from 1,534 records to 1,360, with checks for duplicates, outliers and missing values
- Sample overview and missing-value analysis
- Hypothesis, and the discussion and conclusion sections
- Methods and statistical models, together with the team

## Acknowledgments

Dataset: Mukherjee, S., Nateghi, R., & Hastak, M. (2018). *A multi-hazard approach to assess severe weather-induced major power outage risks in the U.S.* Purdue LASCI.

This is a public mirror of a private course repository, shared for portfolio purposes with the consent of the team.
