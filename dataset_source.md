# Dataset Source

## Source
Dataset Source: Synthetic dataset provided as part of the Business Analytics and Machine Learning project assignment for academic use.

## Description
This dataset (`part_4_marketing_budget_optimization.csv`) contains 420 marketing campaigns across 5 regions (East, North, Central, South, West) from January 2023 to November 2024.

## Columns
- **CampaignID**: Unique identifier for each campaign
- **Month**: Campaign month (YYYY-MM format)
- **Region**: Geographic region (East, North, Central, South, West)
- **TV_Spend**: Television advertising spend ($)
- **Radio_Spend**: Radio advertising spend ($)
- **SocialMedia_Spend**: Social media advertising spend ($)
- **SearchAds_Spend**: Search engine advertising spend ($)
- **Influencer_Spend**: Influencer marketing spend ($)
- **Sales_Revenue**: Total sales revenue generated ($) - Target Variable

## Data Quality Notes
- 4 missing values in SocialMedia_Spend (filled with median)
- Outliers detected in TV_Spend, Influencer_Spend, and Sales_Revenue (capped at 99th percentile)
- No duplicate records
- Month column converted from string to datetime

## Usage
This dataset is designed for multiple linear regression analysis to optimize marketing budget allocation across different channels.

## Disclaimer
This is a synthetic dataset created for educational purposes. It does not represent real customer or company data.
