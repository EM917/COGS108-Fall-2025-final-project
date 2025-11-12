# Member D: Data Cleaning and Outlier Detection Report

## 1. Data Loading
- File: `data/01-interim/outages_clean.csv`
- Shape: 1534 rows × 9 columns

## 2. Logical Error Checks

### 2.1 Duplicate Rows
- Found: 61
- Action: Removed

### 2.2 Data Types
- Action: Converted key columns to numeric

### 2.3 Non-positive Values
- Found: 191
- Action: Set to NaN (includes negatives and zeros)

### 2.4 Invalid Proportions
- Found: 0
- Action: Set to NaN

## 3. Statistical Outlier Detection

### 3.1 Boxplot Visualization

**OUTAGE.DURATION**: ![OUTAGE.DURATION](boxplot_outage_duration.png)

**DEMAND.LOSS.MW**: ![DEMAND.LOSS.MW](boxplot_demand_loss_mw.png)

**CUSTOMERS.AFFECTED**: ![CUSTOMERS.AFFECTED](boxplot_customers_affected.png)

### 3.2 Outlier Detection Results

| Column | IQR Method | Z-score Method |
|--------|------------|----------------|
| `OUTAGE.DURATION` | 136 (10.0%) | 19 (1.4%) |
| `DEMAND.LOSS.MW` | 37 (12.6%) | 5 (1.7%) |
| `CUSTOMERS.AFFECTED` | 83 (9.5%) | 17 (1.9%) |

## 4. Outlier Handling Decision

**Decision: RETAIN ALL STATISTICAL OUTLIERS**

**Rationale**:
1. This dataset focuses on major power outages (≥50,000 customers or ≥300 MW)
2. Extreme values represent real disaster events (hurricanes, severe storms)
3. Research question requires analyzing long outage durations
4. Removing outliers would introduce bias and underestimate true impacts

**Summary**: Logical errors were corrected; statistical outliers were retained

## 5. Missing Value Handling

- **Essential columns**: `OUTAGE.DURATION`, `PC.REALGSP.STATE`, `POPPCT_URBAN`
- **Action**: Drop rows with missing essential values
- **Rows before**: 1,473
- **Rows dropped**: 113 (7.7%)
- **Rows after**: 1,360

## 6. Final Data Quality

- **Total rows**: 1,360
- **Total columns**: 9
- **Data completeness**: 87.1%

### Key Column Statistics

| Column | Count | Mean | Median | Std | Min | Max |
|--------|-------|------|--------|-----|-----|-----|
| `OUTAGE.DURATION` | 1,360 | 2785 | 930 | 5993 | 1 | 108653 |
| `DEMAND.LOSS.MW` | 288 | 1364 | 500 | 3578 | 300 | 41788 |
| `CUSTOMERS.AFFECTED` | 847 | 178335 | 100000 | 311436 | 1 | 3241437 |

## 7. Output Files
- ✅ Cleaned data: `data/02-processed/outages_final_clean.csv`
- ✅ Cleaning report: `data/03-reports/task_d_cleaning_report.md`
- ✅ Boxplots: `data/03-reports/boxplot_*.png`
