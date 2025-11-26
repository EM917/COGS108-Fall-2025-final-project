import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pandas.api.types import is_numeric_dtype

sns.set_style("whitegrid")

def plot_hist(df, col, bins=30, ax=None, title=None):
    """Histogram for numeric columns; count-plot for categorical columns."""
    created_fig = False
    if ax is None:
        fig, ax = plt.subplots(figsize=(14, 6))
        created_fig = True

    if is_numeric_dtype(df[col]):
        sns.histplot(df[col], bins=bins, ax=ax)
    else:
        sns.countplot(x=col, data=df, ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=75, ha="right")

    ax.set_title(title if title else f"Distribution of {col}")
    ax.set_xlabel(col)

    if created_fig:
        plt.tight_layout()

    return ax


def plot_box(df, col, by=None, ax=None, title=None):
    """Boxplot, optionally grouped by a categorical column."""
    if ax is None:
        fig, ax = plt.subplots()
    if by is None:
        sns.boxplot(y=df[col], ax=ax)
    else:
        sns.boxplot(x=by, y=col, data=df, ax=ax)
    ax.set_title(title if title else f"Boxplot of {col}")
    return ax


def plot_missingness_bar(df, ax=None, title="Missing values by column"):
    """Bar chart for proportion of missing values per column."""
    if ax is None:
        fig, ax = plt.subplots()
    missing = df.isna().mean().sort_values(ascending=False)
    missing.plot(kind="bar", ax=ax)
    ax.set_ylabel("Proportion missing")
    ax.set_title(title)
    return ax
