# Marketing Budget Optimization using Linear Regression

## Project Overview

This project analyzes marketing spend data across multiple channels (TV, Radio, Social Media, Search Ads, Influencer) to build a predictive model and optimize budget allocation for maximum sales revenue.

**Role**: Business Analyst  
**Objective**: Identify the most effective marketing channels and recommend optimal budget allocation  
**Dataset**: 420 marketing campaigns (Jan 2023 - Nov 2024) across 5 regions

---

## Business Problem

### Why Marketing Budget Optimization Matters
Marketing budget optimization is critical because:
- Companies often allocate budgets based on tradition rather than data
- Some channels deliver significantly higher returns than others
- Misallocation wastes resources and reduces overall revenue
- Data-driven decisions maximize ROI and competitive advantage

### What We Want to Predict
We want to predict **Sales Revenue** based on marketing spend across five channels:
- TV Spend
- Radio Spend
- Social Media Spend
- Search Ads Spend
- Influencer Spend

### Why This Is a Regression Problem
Sales Revenue is a continuous numerical variable. We use multiple linear regression to model the relationship between continuous marketing spend inputs and continuous revenue output.

### How Regression Helps Business Decision-Making
- **Quantifies impact**: Each coefficient tells us exactly how much revenue each dollar generates per channel
- **Enables forecasting**: Predict revenue for different budget scenarios
- **Supports optimization**: Identify which channels to expand or reduce
- **Reduces risk**: Data-backed decisions vs. gut feeling

---

## Dataset Description

| Column | Description | Type |
|--------|-------------|------|
| CampaignID | Unique campaign identifier | String |
| Month | Campaign month (YYYY-MM) | DateTime |
| Region | Geographic region (East, North, Central, South, West) | Categorical |
| TV_Spend | Television advertising spend ($) | Numeric |
| Radio_Spend | Radio advertising spend ($) | Numeric |
| SocialMedia_Spend | Social media advertising spend ($) | Numeric |
| SearchAds_Spend | Search engine advertising spend ($) | Numeric |
| Influencer_Spend | Influencer marketing spend ($) | Numeric |
| Sales_Revenue | Total sales revenue generated ($) | Numeric (Target) |

**Dataset Source**: Synthetic dataset for academic use. See `dataset_source.md` for details.

---

## Data Cleaning Summary

| Issue | Action Taken | Records Affected |
|-------|-------------|------------------|
| Missing values (SocialMedia_Spend) | Filled with median (31.70) | 4 values |
| Outliers in TV_Spend | Capped at 99th percentile (79.52) | 2 records |
| Outliers in Influencer_Spend | Capped at 99th percentile (29.91) | 3 records |
| Outliers in Sales_Revenue | Capped at 99th percentile (599.71) | 2 records |
| Data type (Month) | Converted to datetime | All 420 records |
| Duplicate rows | None found | 0 records |

**Data Quality Assessment**: The dataset is of good quality with minimal missing values and manageable outliers. After cleaning, it is suitable for regression modeling.

---

## EDA Insights

### Key Findings from Exploratory Data Analysis:

1. **Channel Distributions**: All spend channels show right-skewed distributions, indicating most campaigns have moderate spends with few high-budget campaigns.

2. **Correlation with Sales**:
   - **Search Ads**: 0.624 (strongest)
   - **TV Spend**: 0.530 (strong)
   - **Radio Spend**: 0.450 (moderate)
   - **Social Media**: 0.175 (weak)
   - **Influencer**: -0.010 (negligible)

3. **Regional Variations**: North region has highest average sales ($437), while West has lowest ($399).

4. **Total Spend Correlation**: Strong correlation (0.875) between total marketing spend and sales confirms marketing investment drives revenue.

---

## Regression Model Summary

### Model: Multiple Linear Regression
```
Sales_Revenue = 134.02 + 2.10*(TV) + 3.36*(Radio) + 0.71*(Social) + 2.71*(Search) + 0.20*(Influencer)
```

### Coefficient Interpretation

| Channel | Coefficient | Business Meaning |
|-----------|-------------|------------------|
| TV Spend | 2.10 | Every $1 spent on TV generates $2.10 in sales |
| Radio Spend | 3.36 | Every $1 spent on Radio generates $3.36 in sales |
| Social Media | 0.71 | Every $1 spent on Social Media generates $0.71 in sales |
| Search Ads | 2.71 | Every $1 spent on Search Ads generates $2.71 in sales |
| Influencer | 0.20 | Every $1 spent on Influencer generates $0.20 in sales |

**Intercept (134.02)**: Baseline sales revenue when all marketing spends are $0.

---

## Model Evaluation Results

| Metric | Value | Business Interpretation |
|--------|-------|------------------------|
| **MAE** | 17.58 | Average prediction error: ~$18 |
| **MSE** | 544.99 | Penalizes large errors |
| **RMSE** | 23.34 | Typical prediction error: ~$23 |
| **R² Score** | 0.9159 | Model explains 91.6% of sales variance |
| **MAPE** | 4.40% | Average percentage error: 4.4% |

**Assessment**: The model performs excellently with an R² of 0.92, indicating it captures most of the variation in sales revenue. The 4.4% MAPE is well within acceptable bounds for business planning.

---

## ROI and Channel Effectiveness

### Return on Ad Spend (ROAS) by Channel:

| Channel | ROAS | Efficiency Score | Verdict |
|---------|------|-----------------|---------|
| Radio | 3.36x | 0.161 | **Most Efficient** |
| Search Ads | 2.71x | 0.073 | Highly Efficient |
| TV | 2.10x | 0.050 | Efficient |
| Social Media | 0.71x | 0.023 | **Inefficient** |
| Influencer | 0.20x | 0.013 | **Least Efficient** |

### Revenue Attribution (Model-Based):
- Search Ads: 35.5%
- TV: 30.9%
- Radio: 24.7%
- Social Media: 7.8%
- Influencer: 1.1%

---

## Budget Recommendations

### Specific Recommendations:

| Channel | Current Budget | Recommended Budget | Change | Action |
|---------|---------------|-------------------|--------|--------|
| TV | $17,533 (28.5%) | $14,207 (23.1%) | -19.0% | **Decrease** |
| Radio | $8,776 (14.3%) | $22,700 (37.0%) | +158.6% | **Increase** |
| Social Media | $13,077 (21.3%) | $4,821 (7.8%) | -63.1% | **Decrease** |
| Search Ads | $15,617 (25.4%) | $18,325 (29.8%) | +17.3% | **Increase** |
| Influencer | $6,427 (10.5%) | $1,379 (2.2%) | -78.5% | **Decrease** |

### Key Recommendations:

1. **Increase Radio Budget Significantly** (+159%)
   - Highest ROAS (3.36x) and efficiency score (0.161)
   - Currently under-invested at only 14.3% of budget
   - Strongest revenue per dollar spent

2. **Increase Search Ads Budget** (+17%)
   - Second highest ROAS (2.71x)
   - Strong correlation with sales (0.624)
   - Already receives substantial budget, but worth expanding

3. **Decrease Social Media Budget** (-63%)
   - ROAS below break-even (0.71x)
   - Weak correlation with sales (0.175)
   - Consider reallocating to higher-performing channels

4. **Decrease Influencer Budget** (-79%)
   - Lowest ROAS (0.20x) - loses 80 cents per dollar spent
   - Near-zero correlation with sales
   - Appears ineffective for direct revenue generation

5. **Slightly Decrease TV Budget** (-19%)
   - Moderate efficiency (2.10x ROAS)
   - Reallocate savings to higher-ROI channels

### Projected Impact:
- **Current average revenue per campaign**: $418
- **Recommended average revenue per campaign**: $514
- **Improvement per campaign**: +$96 (+22.9%)
- **Total annual improvement**: +$40,194

### Additional Data Needed:
- Customer acquisition cost (CAC) by channel
- Customer lifetime value (CLV) by channel
- Brand awareness metrics (not just direct sales)
- Seasonal/trend effects on channel performance
- Competitor spend data for benchmarking
- Attribution window (how long after ad exposure do conversions occur)

### Risks to Consider:
1. **Diminishing Returns**: Increasing spend in high-ROI channels may eventually hit saturation points
2. **Brand Building**: Social Media and Influencer may contribute to brand awareness not captured in direct sales
3. **Channel Interaction**: Channels may work synergistically; reducing one could hurt another
4. **Market Changes**: Consumer behavior and platform algorithms change over time
5. **Implementation Costs**: Reallocating budgets may involve contract renegotiations and transition costs
6. **Short-term vs Long-term**: Some channels (TV, Influencer) may have longer-term brand effects

---

## Project Structure

```
marketing-budget-optimization/
├── README.md                          # This file
├── main.py                            # Executable Python script
├── notebook.ipynb                     # Jupyter notebook with full analysis
├── requirements.txt                   # Python dependencies
├── dataset_source.md                  # Dataset documentation
├── part_4_marketing_budget_optimization.csv  # Dataset
└── images/                            # Generated visualizations
    ├── fig1_channel_distributions.png
    ├── fig2_scatter_plots.png
    ├── fig3_correlation_heatmap.png
    ├── fig4_region_analysis.png
    ├── fig5_model_coefficients.png
    ├── fig6_model_evaluation.png
    ├── fig7_roi_analysis.png
    └── fig8_budget_recommendation.png
```

---

## How to Run the Project

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. **Clone or download the repository**
```bash
git clone <repository-url>
cd marketing-budget-optimization
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the analysis script**
```bash
python main.py
```

4. **Or open the Jupyter notebook**
```bash
jupyter notebook notebook.ipynb
```

### Expected Output
- Console output with model metrics, coefficients, and recommendations
- Visualization images saved to `images/` directory

---

## Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3.8+ | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning (Linear Regression) |
| Jupyter | Interactive analysis environment |

---

## Conclusion

This analysis demonstrates that **Radio** and **Search Ads** are the most effective marketing channels, delivering ROAS of 3.36x and 2.71x respectively. **Social Media** and **Influencer** marketing show poor direct revenue impact (0.71x and 0.20x ROAS). 

By reallocating budget from low-performing to high-performing channels, the company could potentially increase average revenue per campaign by **22.9%** ($96 per campaign), translating to approximately **$40,000 additional annual revenue** without increasing total marketing spend.

**Note**: While this analysis focuses on direct sales attribution, brand-building effects of social media and influencer marketing should be considered before completely eliminating these channels.

---

*Project completed as part of Business Analytics and Machine Learning coursework.*
