# Profit-Secure-TradingBot-Analysis
Data analysis of ProfitSecure_trading_bot performance on MT5 platform using Python and Pandas.

# Profit Secure Trading Bot – Data Analysis

## 1. Project Overview

After a full year of testing the Profit_Secure_Trading_Bot and collecting a substantial amount of trading data, I decided to conduct a comprehensive data analysis using Pandas and create visualizations of the bot's performance. This project focuses on analyzing the trading performance of my Profit Secure Forex trading bot using Python and Pandas.

The dataset was exported from MetaTrader 5 (MT5) and contains historical trading records. The main objective was to clean, validate, analyze, and visualize trading data to identify performance patterns and evaluate the bot's historical results.

This project demonstrates practical data analysis skills, including data extraction, data validation, data cleaning, exploratory data analysis (EDA), and data visualization.

## 2. Tools & Technologies

- **Python** – Main programming language
- **Pandas** – Data manipulation, cleaning, and analysis
- **Matplotlib** – Data visualization
- **PyCharm** – Development environment
- **MetaTrader 5** – Source of historical trading data

## 3. Data Extraction & Preparation

- Imported historical trading data from a CSV file using Pandas.
- Selected 281 relevant trade records for analysis.
- Renamed columns to provide clear and consistent column names.
- Removed unnecessary columns, including TP, Commission, and additional empty columns.
- Excluded the Commission column because the demo account used for this dataset had no trading commissions.

## 4. Data Validation

Performed initial data validation to check the structure and quality of the dataset.

Validation steps included:

- Checking DataFrame dimensions and column names.
- Inspecting data types and missing values.
- Checking for duplicate rows.
- Checking for duplicate Trade IDs.
- Reviewing missing values in the Stop Loss column.

The dataset contained no duplicate rows or duplicate Trade IDs. One missing Stop Loss value was retained in the dataset.

## 5. Data Cleaning

Applied Pandas data cleaning techniques to prepare the dataset for analysis.

Cleaning operations included:

- Renaming columns for better readability.
- Removing irrelevant columns.
- Converting numerical columns from string to numeric data types using `pd.to_numeric()`.
- Removing whitespace from numerical values using string replacement and regular expressions.
- Handling invalid numerical conversions using `errors="coerce"`.
- Converting Open Time and Close Time columns to datetime format using `pd.to_datetime()`.
- Converting Close Price to a numeric data type.

After cleaning, the dataset contained 281 rows and 11 columns.

## 6. Exploratory Data Analysis (EDA)

Performed exploratory data analysis to examine the trading bot's historical performance.

### Basic Statistical Analysis

Calculated the following performance metrics:

- Average Profit
- Median Profit
- Number of Winning Trades
- Number of Losing Trades
- Number of Break-Even Trades
- Win Rate
- Gross Profit
- Gross Loss
- Net Profit
- Average Winning Trade
- Average Losing Trade
- Largest Winning Trade
- Largest Losing Trade
- Profit Factor

### Currency Pair Analysis

Analyzed trading activity across six currency pairs:

- AUDUSD
- USDJPY
- USDCAD
- EURUSD
- EURCAD
- EURGBP

The analysis included:

- Number of trades per currency pair.
- Net profit per currency pair.

## 7. Key Results

The analysis produced the following results:

| Performance Metric | Result |
|---|---:|
| Total Trades | 281 |
| Winning Trades | 74 |
| Losing Trades | 97 |
| Break-Even Trades | 110 |
| Win Rate | 26.33% |
| Gross Profit | 33,788.85 |
| Gross Loss | 31,670.03 |
| Net Profit | 2,118.82 |
| Average Winning Trade | 456.61 |
| Average Losing Trade | -326.50 |
| Largest Winning Trade | 8,275.20 |
| Largest Losing Trade | -986.09 |
| Profit Factor | 1.07 |

*Note: Win Rate is calculated using all 281 trades, including break-even trades in the denominator. Profit figures are calculated from the Profit column; Swap is excluded from these performance calculations.*

## 8. Data Visualization

Created three visualizations using Matplotlib to present the results of the analysis:

1. **Net Profit per Currency Pair** – Compares the trading results across different currency pairs.
2. **Distribution of Trade Results** – Displays the number of winning, losing, and break-even trades.
3. **Distribution of Trade Profit** – Shows the distribution of individual trade profit values.

All visualizations are saved as PNG files in the `visualizations` directory.

## 9. Project Structure

```text
Profit-Secure-TradingBot-Analysis/
│
├── Profit_Secure_Trades.py
├── README.md
│
└── visualizations/
    ├── profit_per_pair.png
    ├── trade_results.png
    └── profit_distribution.png
```

## 10. Conclusion

This project provided practical experience in working with real-world trading data using Python and Pandas.

The analysis covered the complete data analysis workflow, from importing and validating raw CSV data to cleaning, exploring, calculating performance metrics, and creating visualizations.

The project demonstrates the practical application of Python, Pandas, and Matplotlib for financial data analysis and the ability to transform raw trading records into structured and meaningful analytical results.

## Visualizations

<img src="visualizations/trade_results.png" alt="Distribution of Trade Results" width="600">
<img src="visualizations/profit_distribution.png" alt="Profit Distribution" width="600">
<img src="visualizations/profit_per_pair.png" alt="Profit Per Pair" width="600">
