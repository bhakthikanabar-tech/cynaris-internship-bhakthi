# Week 3 - Day 5: KPI Framework

## Project: EDA on Indian Business Dataset

### 1. Introduction

Key Performance Indicators (KPIs) are measurable values used to evaluate business performance against specific objectives.

This framework uses the Sample - Superstore dataset to monitor sales performance, profitability, customer orders, discounting, and regional performance.

### 2. KPI Definitions

| KPI                         | Formula                                                   | Owner              | Frequency | Target                        |
| --------------------------- | --------------------------------------------------------- | ------------------ | --------- | ----------------------------- |
| Total Sales                 | SUM(Sales)                                                | Sales Manager      | Monthly   | 5% growth                     |
| Total Profit                | SUM(Profit)                                               | Finance Manager    | Monthly   | Positive profit               |
| Profit Margin               | (Total Profit / Total Sales) × 100                        | Finance Manager    | Monthly   | ≥ 15%                         |
| Total Orders                | DISTINCTCOUNT(Order ID)                                   | Sales Manager      | Monthly   | 5% growth                     |
| Average Order Value         | Total Sales / Total Orders                                | Sales Manager      | Monthly   | 5% growth                     |
| Sales Growth                | ((Current Sales - Previous Sales) / Previous Sales) × 100 | Sales Manager      | Monthly   | ≥ 5%                          |
| Average Discount            | AVERAGE(Discount) × 100                                   | Pricing Manager    | Monthly   | ≤ 15%                         |
| Total Quantity Sold         | SUM(Quantity)                                             | Operations Manager | Monthly   | 5% growth                     |
| Regional Sales Contribution | (Regional Sales / Total Sales) × 100                      | Regional Manager   | Monthly   | Monitor regional contribution |
| Category Profit Margin      | (Category Profit / Category Sales) × 100                  | Category Manager   | Monthly   | Positive margin               |

### 3. KPI Classification

#### Leading Indicators

Leading indicators help predict future business performance.

1. Average Discount
2. Total Orders
3. Total Quantity Sold
4. Average Order Value
5. Sales Growth

#### Lagging Indicators

Lagging indicators measure business results that have already occurred.

1. Total Sales
2. Total Profit
3. Profit Margin
4. Regional Sales Contribution
5. Category Profit Margin

### 4. Target Setting

The targets in this framework are proposed management benchmarks and are not actual historical results.

Targets should be reviewed using historical performance, business objectives, market conditions, and available resources.

### 5. Conclusion

This KPI framework provides a structured approach to monitoring retail business performance. It helps management identify sales trends, evaluate profitability, monitor discounting practices, and understand regional and category-level performance.
