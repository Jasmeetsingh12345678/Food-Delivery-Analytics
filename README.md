# Food Delivery Analytics – Python Project

## Project Overview
This project analyzes food delivery operations to identify patterns in delivery performance, customer behaviour, restaurant performance, and operational efficiency.

The objective is to transform raw order-level data into meaningful business insights and recommendations using Python and data analytics techniques.

## Business Objectives
- Evaluate delivery performance across different cities and restaurants.
- Understand customer ordering and spending behaviour.
- Analyze the relationship between delivery distance and delivery time.
- Identify unusual values and investigate potential outliers.
- Develop data-driven recommendations to improve operational efficiency.

## Dataset Overview
- **Total Records:** 5,008 original records
- **Records After Duplicate Removal:** 5,000
- **Columns:** 19
- **Dataset Type:** Synthetic food delivery dataset

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

## Project Workflow
1. Data loading and initial exploration
2. Data quality assessment
3. Data cleaning and duplicate removal
4. Exploratory Data Analysis (EDA)
5. Customer behaviour analysis
6. Delivery performance analysis
7. Outlier detection using the IQR method
8. Data visualization
9. Business insights and recommendations

## Key Business Findings

### Delivery Performance
- Total delivered orders: 4,561
- Delayed orders: 382
- Overall delay rate: 8.38%
- Jaipur recorded the highest city-level delay rate at 10.24%.
- Noida recorded the lowest city-level delay rate at 7.14%.

### Customer Behaviour
- Total unique customers: 1,170
- Repeat customers: 1,087 (92.91%)
- One-time customers: 83 (7.09%)

### Delivery Distance Analysis
- Correlation between delivery distance and delivery time: 0.854.
- Average delivery time increased across higher distance ranges.

### Outlier Analysis
The IQR method was used to investigate unusual values in:
- Order value
- Delivery time
- Preparation time
- Delivery distance
- Delivery fee

Outliers were identified for further investigation rather than automatically removed.

## Business Recommendations
- Investigate the higher delivery delay rate observed in Jaipur.
- Review restaurant preparation and delivery operations.
- Introduce customer retention initiatives.
- Evaluate delivery zones and restaurant allocation.
- Investigate unusual records before modifying or removing them.

## Project Visualizations


## Project Visualizations

### 1. Customer Order Frequency
![Customer Order Frequency](images/customer_order_frequency.png)

### 2. Top 10 Customers by Spending
![Top 10 Customers](images/top_10_customers.png)

### 3. Restaurant Delivery Performance
![Restaurant Delivery Performance](images/restaurant_performance.png)

### 4. City-wise Delivery Performance
![City-wise Delivery Performance](images/city_wise_delivery_delay.png)

### 5. Restaurant Delay Rate Analysis
![Outlier Analysis](images/restaurant_delay_percentage.png)

## Project Structure

```text
Food_Delivery_Project/
│
├── data/
│
├── src/
│   ├── data_cleaning.py
│   ├── visualizations.py
│   └── main.py
│
├── business_insights.md
├── README.md
└── requirements.txt
```

## How to Run the Project

1. Clone or download this repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Run the project:

```bash
python src/main.py
```

## Project Note
This project uses a synthetic dataset. The findings demonstrate analytical methods and patterns within the dataset and should not be interpreted as verified real-world company performance.

## Skills Demonstrated
Python | Pandas | NumPy | Data Cleaning | Exploratory Data Analysis | Statistical Analysis | Outlier Detection | Data Visualization | Business Insights

## Conclusion

This project demonstrates how Python-based data analytics can
be used to evaluate food delivery operations, understand customer
behaviour, identify operational patterns, and investigate unusual
data points.

The analysis highlights opportunities to improve delivery
efficiency, customer retention, and operational decision-making.