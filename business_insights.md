# Food Delivery Analytics – Business Insights

## 1. Delivery Performance

- Total delivered orders: 4,561
- Delayed orders: 382
- Overall delay rate: 8.38%
- Highest delay rate: Jaipur (10.24%)
- Lowest delay rate: Noida (7.14%)

**Business Insight:** Delivery performance varies across cities. Jaipur requires further investigation to identify potential operational issues.

## 2. Customer Behaviour

- Total unique customers: 1,170
- Repeat customers: 1,087 (92.91%)
- One-time customers: 83 (7.09%)

**Business Insight:** Most customers placed multiple delivered orders. Maintaining service quality and customer satisfaction may help encourage repeat purchases.

## 3. Delivery Distance and Time

- Correlation between distance and delivery time: 0.854

**Business Insight:** Longer delivery distances are strongly associated with longer delivery times. Optimizing delivery zones and restaurant allocation could improve delivery efficiency.

## 4. Outlier Analysis

| Variable | Outlier Count | Percentage |
|---|---:|---:|
| Order Value | 211 | 4.63% |
| Delivery Time | 119 | 2.61% |
| Preparation Time | 7 | 0.15% |
| Distance | 143 | 3.16% |
| Delivery Fee | 0 | 0.00% |

**Business Insight:** Order value and delivery distance have the highest outlier percentages. These records should be investigated before making any changes.

## 5. Project Conclusion

This project analyzes food delivery operations, customer behaviour, delivery performance and order characteristics using Python and Pandas.

The findings highlight opportunities to investigate delivery delays, understand customer ordering patterns and improve operational efficiency.

**Note:** This project uses a synthetic dataset. Findings represent patterns in the dataset and are not verified real-world company performance.

## 6. Business Recommendations

### 1. Improve Delivery Performance
- Investigate the reasons behind Jaipur's higher delivery delay rate.
- Review restaurant preparation and delivery operations.
- Monitor orders exceeding the 45-minute delivery threshold.

### 2. Strengthen Customer Retention
- Introduce loyalty rewards for repeat customers.
- Provide personalized offers based on ordering behaviour.
- Identify opportunities to convert one-time customers into repeat customers.

### 3. Optimize Delivery Operations
- Review delivery zones and restaurant allocation.
- Monitor delivery time across different distance ranges.
- Evaluate whether better restaurant-to-customer matching can reduce delivery time.

### 4. Investigate Outliers
- Review unusually high order values and delivery distances.
- Verify whether extreme records represent genuine orders or data-quality issues.
- Avoid removing valid records without business justification.

### 5. Improve Business Reporting
- Develop dashboards to monitor delivery performance.
- Track customer ordering patterns and operational KPIs.
- Review key performance indicators regularly to identify changes.