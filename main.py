"""
Marketing Budget Optimization using Linear Regression
=====================================================
Business Analytics Project - Part 4

This script performs:
1. Data loading and cleaning
2. Exploratory Data Analysis (EDA)
3. Multiple Linear Regression model building
4. Model evaluation
5. ROI and channel effectiveness analysis
6. Budget optimization recommendations

Author: Business Analytics Team
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

# Configuration
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# ============================================================
# 1. DATA LOADING AND CLEANING
# ============================================================
print("=" * 60)
print("MARKETING BUDGET OPTIMIZATION - LINEAR REGRESSION")
print("=" * 60)

# Load dataset
df = pd.read_csv('part_4_marketing_budget_optimization.csv')
print(f"\nDataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# Data cleaning
print("\n--- Data Cleaning ---")

# Convert Month to datetime
df['Month'] = pd.to_datetime(df['Month'])

# Handle missing values (4 in SocialMedia_Spend)
missing_before = df.isnull().sum().sum()
df['SocialMedia_Spend'].fillna(df['SocialMedia_Spend'].median(), inplace=True)
print(f"Filled {missing_before} missing values with median")

# Handle outliers (cap at 99th percentile)
for col in ['TV_Spend', 'Influencer_Spend', 'Sales_Revenue']:
    p99 = df[col].quantile(0.99)
    df[col] = df[col].clip(upper=p99)
print("Capped outliers at 99th percentile for TV_Spend, Influencer_Spend, Sales_Revenue")

# Check duplicates
duplicates = df.duplicated().sum()
print(f"Duplicate rows: {duplicates}")

print("\nCleaned data summary:")
print(df.describe().round(2))

# ============================================================
# 2. EXPLORATORY DATA ANALYSIS
# ============================================================
print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# Define channels
spend_cols = ['TV_Spend', 'Radio_Spend', 'SocialMedia_Spend', 'SearchAds_Spend', 'Influencer_Spend']

# Correlation analysis
corr_with_sales = df[spend_cols + ['Sales_Revenue']].corr()['Sales_Revenue'].drop('Sales_Revenue')
print("\nCorrelation with Sales Revenue:")
for channel, corr in corr_with_sales.items():
    print(f"  {channel:<20}: {corr:.3f}")

# Create visualizations
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('Marketing Channel Distributions', fontsize=16, fontweight='bold')

channels = spend_cols + ['Sales_Revenue']
titles = ['TV Spend', 'Radio Spend', 'Social Media', 'Search Ads', 'Influencer', 'Sales Revenue']

for ax, col, title in zip(axes.flat, channels, titles):
    ax.hist(df[col], bins=30, color='steelblue', edgecolor='black', alpha=0.7)
    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.set_xlabel('Amount ($)')
    ax.set_ylabel('Frequency')

plt.tight_layout()
plt.savefig('images/channel_distributions.png', dpi=150, bbox_inches='tight')
print("\nSaved: images/channel_distributions.png")

# ============================================================
# 3. MODEL BUILDING
# ============================================================
print("\n" + "=" * 60)
print("MODEL BUILDING - MULTIPLE LINEAR REGRESSION")
print("=" * 60)

# Features and target
X = df[spend_cols]
y = df['Sales_Revenue']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"\nTrain set: {len(X_train)} samples (80%)")
print(f"Test set: {len(X_test)} samples (20%)")

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Coefficients
print("\nModel Coefficients:")
print(f"{'Channel':<20} {'Coefficient':>12} {'Interpretation'}")
print("-" * 60)
for feature, coef in zip(X.columns, model.coef_):
    print(f"{feature:<20} {coef:>12.4f}  → ${coef:.2f} revenue per $1 spend")
print(f"\nIntercept: {model.intercept_:.4f}")

# ============================================================
# 4. MODEL EVALUATION
# ============================================================
print("\n" + "=" * 60)
print("MODEL EVALUATION")
print("=" * 60)

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"\n{'Metric':<25} {'Value':>15}")
print("-" * 45)
print(f"{'MAE':<25} {mae:>15.2f}")
print(f"{'MSE':<25} {mse:>15.2f}")
print(f"{'RMSE':<25} {rmse:>15.2f}")
print(f"{'R² Score':<25} {r2:>15.4f}")

print(f"\nBusiness Interpretation:")
print(f"- Model explains {r2*100:.1f}% of sales variance")
print(f"- Typical prediction error: ${rmse:.2f}")
print(f"- Model is suitable for budget planning decisions")

# ============================================================
# 5. ROI AND CHANNEL EFFECTIVENESS
# ============================================================
print("\n" + "=" * 60)
print("ROI AND CHANNEL EFFECTIVENESS")
print("=" * 60)

total_spend_by_channel = df[spend_cols].sum()
coefficients = dict(zip(spend_cols, model.coef_))

print(f"\n{'Channel':<20} {'Total Spend':>12} {'ROAS':>8} {'Efficiency'}")
print("-" * 55)

for col in spend_cols:
    spend = total_spend_by_channel[col]
    roas = coefficients[col]
    efficiency = coefficients[col] / df[col].mean()
    print(f"{col:<20} ${spend:>10,.2f} {roas:>8.2f}x {efficiency:>10.4f}")

# ============================================================
# 6. BUDGET RECOMMENDATIONS
# ============================================================
print("\n" + "=" * 60)
print("BUDGET RECOMMENDATIONS")
print("=" * 60)

total_budget = total_spend_by_channel.sum()
roas_values = [coefficients[col] for col in spend_cols]
total_roas = sum(roas_values)

print("\nCurrent vs Recommended Allocation:")
print(f"{'Channel':<20} {'Current %':>10} {'Recommended %':>15} {'Action'}")
print("-" * 60)

for col in spend_cols:
    current_pct = (df[col].sum() / total_budget) * 100
    rec_pct = (coefficients[col] / total_roas) * 100
    change = rec_pct - current_pct

    if change > 5:
        action = "INCREASE"
    elif change < -5:
        action = "DECREASE"
    else:
        action = "MAINTAIN"

    print(f"{col:<20} {current_pct:>9.1f}% {rec_pct:>14.1f}% {action:>10}")

# Projected impact
current_avg_revenue = model.intercept_ + sum(coefficients[col] * df[col].mean() for col in spend_cols)
rec_spends = {col: (coefficients[col] / total_roas) * total_budget / len(df) for col in spend_cols}
rec_avg_revenue = model.intercept_ + sum(coefficients[col] * rec_spends[col] for col in spend_cols)

print(f"\nProjected Impact:")
print(f"  Current avg revenue/campaign:  ${current_avg_revenue:.2f}")
print(f"  Recommended avg revenue/campaign: ${rec_avg_revenue:.2f}")
print(f"  Improvement: ${rec_avg_revenue - current_avg_revenue:.2f} per campaign")
print(f"  Annual improvement: ${(rec_avg_revenue - current_avg_revenue) * len(df):,.2f}")

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE")
print("=" * 60)
