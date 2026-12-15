import pandas as pd

# Read the food delivery dataset
df = pd.read_csv("data/food_delivery_dataset.csv")

# Display the first 5 rows
print(df.head())

print("Dataset Shape", df.shape)
print("Total Rows", df.shape[0])
print("Total Columns", df.shape[1])

print("Columns Names", df.columns.tolist())

print("\nDataset Information:")
df.info()
print("\nMissing Values", df.isnull().sum())

# Missing value analysis
missing_summary = pd.DataFrame({
    "Missing_count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().mean() * 100).round(2)
})

missing_summary = missing_summary[missing_summary["Missing_count" ] > 0]

print("\nMissing Value Summary:")
print(missing_summary.sort_values(by = "Missing_Percentage", ascending=False))

# Inspect rows with missing customer ratings
rating_missing = df[df["customer_rating"].isnull()]

print("Missing Rating Records")
print(rating_missing.head(10))

print("Total Missing Rating Records", len(rating_missing))

# Investigate missing delivery fees
fee_missing = df[df["delivery_fee_inr"].isnull()]
print("\nMissing Delivery Fee Records:")
print(fee_missing[["order_id", "order_status", "city", "distance_km"]].head(10))
print("Total Missing Delivery Fees:", len(fee_missing))

# Investigate missing distances
distance_missing = df[df["distance_km"].isnull()]
print("\nMissing Distance Records:")
print(distance_missing[["order_id", "order_status", "city", "delivery_fee_inr"]].head(10))
print("Total Missing Distances:", len(distance_missing))

# Missing values by order status

status_missing_analysis = df.groupby("order_status").agg(
    total_orders = ("order_id", "count"),
    missing_rating = ("customer_rating", lambda x: x.isnull().sum()),
    missing_delivery_fees = ("delivery_fee_inr", lambda x: x.isnull().sum()),
    missing_distance = ("distance_km", lambda x: x.isnull().sum())
)
# Missing value percentages by order status
status_missing_analysis["missing_rating_pct"] = (status_missing_analysis["missing_rating"] / 
                                                 status_missing_analysis["total_orders"] * 100).round(2)

# Missing delivery fee percentage
status_missing_analysis["missing_delivery_fee_pct"] = (status_missing_analysis["missing_delivery_fees"] / 
                                                       status_missing_analysis["total_orders"] * 100).round(2)

# Missing distance percentage
status_missing_analysis["missing_distance_pct"] = (status_missing_analysis["missing_distance"] /
                                                   status_missing_analysis["total_orders"] * 100).round(2)

print("\nMissing Values By Order Status")
print(status_missing_analysis)

duplicated = df[df.duplicated(keep=False)]
print(duplicated)

# Remove duplicate rows without modifying original df
df_clean = df.drop_duplicates().copy()

# Compare original and cleaned datasets
print("Original Dataset Shape:", df.shape)
print("Cleaned Dataset Shape:", df_clean.shape)

# Calculate removed rows
rows_removed = df.shape[0] - df_clean.shape[0]

print("Total Duplicate Rows Removed:", rows_removed)

# Missing value analysis
missing_summary = pd.DataFrame({
    "Missing_count": df_clean.isnull().sum(),
    "Missing_Percentage": (df_clean.isnull().mean() * 100).round(2)
})

missing_summary = missing_summary[missing_summary["Missing_count" ] > 0]

print("\nMissing Value Summary:")
print(missing_summary.sort_values(by = "Missing_Percentage", ascending=False))

# Missing values by order status

status_missing_analysis = df_clean.groupby("order_status").agg(
    total_orders = ("order_id", "count"),
    missing_rating = ("customer_rating", lambda x: x.isnull().sum()),
    missing_delivery_fees = ("delivery_fee_inr", lambda x: x.isnull().sum()),
    missing_distance = ("distance_km", lambda x: x.isnull().sum())
)
# Missing value percentages by order status
status_missing_analysis["missing_rating_pct"] = (status_missing_analysis["missing_rating"] / 
                                                 status_missing_analysis["total_orders"] * 100).round(2)

# Missing delivery fee percentage
status_missing_analysis["missing_delivery_fee_pct"] = (status_missing_analysis["missing_delivery_fees"] / 
                                                       status_missing_analysis["total_orders"] * 100).round(2)

# Missing distance percentage
status_missing_analysis["missing_distance_pct"] = (status_missing_analysis["missing_distance"] /
                                                   status_missing_analysis["total_orders"] * 100).round(2)

print("\nMissing Values By Order Status")
print(status_missing_analysis)


# Investigate rows with missing delivery fees

fee_missing = df_clean[df_clean["delivery_fee_inr"].isnull()]

# Display relevant columns
print("\nMissing Delivery Fee Records:")
print(fee_missing[[
    "order_id",
    "order_status",
    "city",
    "distance_km",
    "platform"
]])

# Total missing delivery fee records
print("\nTotal Missing Delivery Fees:", len(fee_missing))

# Missing delivery fees by order status
missing_by_status = fee_missing.groupby("order_status").size()

print("\nMissing Delivery Fees by Order Status:")
print(missing_by_status)

# Count missing delivery fees by city
missing_by_city = fee_missing.groupby("city").size().sort_values(ascending=False)

print("\nMissing Delivery Fees by City:")
print(missing_by_city)

# Count missing delivery fees by platform
missing_by_platform = fee_missing.groupby("platform").size().sort_values(ascending=False)

print("\nMissing Delivery Fees by Platform:")
print(missing_by_platform)

# missing delivery fee percentage by platform.
missing_delivery_fee_pct = (missing_by_platform / df_clean.groupby("platform").size() * 100).round(2)
print(missing_delivery_fee_pct)

missing_delivery_pct_city = (missing_by_city / df_clean.groupby("city").size() * 100). round(2)
print("\nmissing_delivery_pct_city")
print(missing_delivery_pct_city)

# Missing customer ratings by platform
missing_rating_by_platform = (df_clean[df_clean["customer_rating"].isnull()].groupby("platform").size())

# Total orders by platform
total_order_by_platform = df_clean.groupby("platform").size()

missing_customer_rating_pct = (missing_rating_by_platform / total_order_by_platform * 100).round(2)

print("\nMissing Customer Rating Percentage by Platform:")
print(missing_customer_rating_pct)

# Investigate delivered orders with missing customer ratings
delivered_missing_rating = df_clean[
    (df_clean["order_status"] == "Delivered") &
    (df_clean["customer_rating"].isnull())
]

# Display relevant columns
print("\nDelivered Orders With Missing Customer Ratings:")

print(delivered_missing_rating[[
    "order_id",
        "restaurant_name",
        "city",
        "delivery_time_min",
        "order_value_inr"
]])

# Total number of records
print("\nTotal Delivered Orders With Missing Ratings:",
      len(delivered_missing_rating))

delivery_time = delivered_missing_rating["delivery_time_min"].agg(
    ["mean", "median", "min", "max"]
)

print("\nDelivery Time Statistics:")
print(delivery_time)

delivered_with_rating = df_clean[
    (df_clean["order_status"] == "Delivered") &
    (df_clean["customer_rating"].notnull())]

missing_rating = delivered_missing_rating["delivery_time_min"].agg(["mean", "median"])
with_rating = delivered_with_rating["delivery_time_min"].agg(["mean", "median"])

print(missing_rating)
print(with_rating)

# Delivery time analysis by platform
platform_delivery = df_clean[
    df_clean["order_status"] == "Delivered"
].groupby("platform").agg(
    total_orders = ("order_id", "count"),
    average_delivery_time = ("delivery_time_min", "mean"),
    median_delivery_time = ("delivery_time_min", "median"),
    maximum_delivery_time = ("delivery_time_min", "max"),
    minimum_delivery_time = ("delivery_time_min", "min")
).round(2)

print("\nDelivery Time Analysis by Platform:")
print(platform_delivery)

## Identify delayed deliveries (more than 45 minutes)
delayed_orders = df_clean[(df_clean["order_status"] == "Delivered") &
                         (df_clean["delivery_time_min"] > 45)]

# Analyze delayed orders by city
delayed_by_city = delayed_orders.groupby("city").agg(
    delayed_order = ("order_id", "count"),
    average_delivery_time = ("delivery_time_min", "mean"),
    maximum_delivery_time = ("delivery_time_min", "max")
).sort_values(by="delayed_order", ascending=False).round(2)

print("\nDelayed Deliveries by City:")
print(delayed_by_city)

print("\nTotal Delayed Orders:", len(delayed_orders))

# Total delivered orders by city
total_delivered_city = (df_clean[df_clean["order_status"] == "Delivered"]
                        .groupby("city")["order_id"]
                        .count())
                        

# Delayed orders by city
delayed_city_count = delayed_orders.groupby("city")["order_id"].count()

# Combine both metrics
city_delay_analysis = pd.DataFrame({
    "total_delivered": total_delivered_city,
    "delayed_order": delayed_city_count
}).fillna(0)

# Calculate delay percentage
city_delay_analysis["delayed_percentage"] = (
    city_delay_analysis["delayed_order"] /
    city_delay_analysis["total_delivered"] * 100
).round(2)

# Sort cities by delay percentage
city_delay_analysis = city_delay_analysis.sort_values(by="delayed_percentage", ascending=False)

print("\nCity Wise Delivery Delay Analysis:")
print(city_delay_analysis)

# Restaurant-wise delayed delivery analysis
restaurant_delay = delayed_orders.groupby("restaurant_name").agg(
    delayed_orders = ("order_id", "count"),
    average_delivery_time = ("delivery_time_min", "mean"),
    maximum_delivery_time = ("delivery_time_min", "max")
).sort_values(by="delayed_orders", ascending=False).round(2)

print("\nRestaurant-wise Delayed Delivery Analysis:")
print(restaurant_delay)

# Total delivered orders by restaurant
total_restaurant_orders = (df_clean[df_clean["order_status"] == "Delivered"]
                           .groupby("restaurant_name")["order_id"]
                           .count())

# Delayed orders by restaurant
delayed_restaurant_orders = delayed_orders.groupby("restaurant_name")["order_id"].count()

# Combine both metrics
restaurant_delay_analysis = pd.DataFrame({
    "total_delivered": total_restaurant_orders,
    "delayed_orders": delayed_restaurant_orders
}).fillna(0)

# Calculate delay percentage
restaurant_delay_analysis["delay_percentage"] = (
    restaurant_delay_analysis["delayed_orders"] / restaurant_delay_analysis["total_delivered"] * 100
).round(2)

# Sort by highest delay percentage
restaurant_delay_analysis = restaurant_delay_analysis.sort_values(by="delay_percentage", ascending=False)

print("\nRestaurant-wise Delay Percentage:")
print(restaurant_delay_analysis)



# Overall delivery performance

total_delivered_orders = len(
    df_clean[df_clean["order_status"] == "Delivered"]
)

total_delayed_orders = len(delayed_orders)

overall_delay_percentage = round((
    total_delayed_orders / total_delivered_orders * 100
),2)

print("Total Delivered Orders:", total_delivered_orders)
print("Total Delayed Orders:", total_delayed_orders)
print("Overall Delay Percentage:", overall_delay_percentage, "%")

# ==========================================
# CUSTOMER BEHAVIOUR ANALYSIS
# ==========================================

# Filter delivered orders

customer_data = df_clean[
    df_clean["order_status"] == "Delivered"
].copy()

# Basic customer information

total_customer_orders = len(customer_data)

unique_customers = customer_data["customer_id"].nunique()

missing_customer_ids = customer_data["customer_id"].isnull().sum()

print("\nCUSTOMER DATA SUMMARY")
print("Total Delivered Orders:", total_customer_orders)
print("Total Unique Customers:", unique_customers)
print("Missing Customer IDs:", missing_customer_ids)

# Customer-wise order and spending analysis
customer_analysis = customer_data.groupby("customer_id").agg(
    total_order = ("order_id", "count"),
    total_spending = ("order_value_inr", "sum"),
    average_order_value = ("order_value_inr", "mean")
).round(2).sort_values(by="total_spending", ascending=False)

print("\nTOP 10 CUSTOMERS BY SPENDING:")
print(customer_analysis.head(10))

# Repeat vs one-time customer analysis

customer_order_frequency = customer_analysis["total_order"]

# One-time customers
one_time_customers = (customer_analysis["total_order"] == 1).sum()

# Repeat customers
repeat_customers = (customer_analysis["total_order"] > 1).sum()

# Calculate percentages
one_time_percentage = round(one_time_customers / unique_customers * 100, 2)

repeat_percentage = round(repeat_customers / unique_customers * 100, 2)

print("\nCUSTOMER ORDER FREQUENCY ANALYSIS")

print("One-time Customers:", one_time_customers)
print("Repeat Customers:", repeat_customers)

print("One-time Customer Percentage:", one_time_percentage, "%")
print("Repeat Customer Percentage:", repeat_percentage, "%")


# Customer order frequency distribution
order_frequency_distribution = (
    customer_analysis["total_order"].value_counts().sort_index()
)

print("\nCUSTOMER ORDER FREQUENCY DISTRIBUTION")
print(order_frequency_distribution)

# Customer order frequency percentage

order_frequency_pct = (
    order_frequency_distribution / unique_customers * 100
).round(2)

print("\nCUSTOMER ORDER FREQUENCY PERCENTAGE")
print(order_frequency_pct)


# City-wise delayed delivery analysis

# Filter only delivered orders

city_delivery_data = df_clean[
    df_clean["order_status"] == "Delivered"
]

# Create a delayed delivery flag
city_delivery_data["is_delayed"] = (
    city_delivery_data["delivery_time_min"] > 45
)

# Aggregate delivery metrics by city
city_delay_analysis = city_delivery_data.groupby("city").agg(
    total_delivered_orders = ("order_id", "count"),
    delayed_orders = ("is_delayed", "sum")
)

# Calculate delayed delivery percentage
city_delay_analysis["delay_percentage"] = (
    city_delay_analysis["delayed_orders"] / city_delay_analysis["total_delivered_orders"] * 100
).round(2)

# Sort cities by delayed delivery percentage
city_delay_analysis = city_delay_analysis.sort_values(
    by="delay_percentage",
    ascending=False
)
print("\nCity-wise Delayed Delivery Analysis:")
print(city_delay_analysis)


# Restaurant-wise delivery performance analysis

# Filter only delivered orders
restaurant_delivery_data = df_clean[
    df_clean["order_status"] == "Delivered"
].copy()

# Create delayed delivery flag
restaurant_delivery_data["is_delayed"] = (
    restaurant_delivery_data["delivery_time_min"] > 45
)

# Aggregate restaurant performance
restaurant_analysis = restaurant_delivery_data.groupby("restaurant_name").agg(
    total_delivered_orders=("order_id", "count"),
    average_delivery_time=("delivery_time_min", "mean"),
    delayed_orders=("is_delayed", "sum")
)

# Calculate delayed delivery percentage
restaurant_analysis["delay_percentage"] = (
    restaurant_analysis["delayed_orders"]
    / restaurant_analysis["total_delivered_orders"] * 100
).round(2)

# Round average delivery time
restaurant_analysis["average_delivery_time"] = (
    restaurant_analysis["average_delivery_time"].round(2)
)

# Sort by average delivery time
restaurant_analysis = restaurant_analysis.sort_values(
    by="average_delivery_time",
    ascending=False
)

print("\nRestaurant-wise Delivery Performance:")
print(restaurant_analysis)

# OUTLIER ANALYSIS

# Part 1: Order Value Analysis

print("\nORDER VALUE DESCRIPTIVE STATISTICS")

print(df_clean["order_value_inr"].describe())

# Calculate Q1 and Q3
Q1 = df_clean["order_value_inr"].quantile(0.25)
Q3 = df_clean["order_value_inr"].quantile(0.75)

# Calculate Interquartile Range
IQR = Q3 - Q1

# Calculate lower and upper boundaries
lower_bound = Q1 - (1.5 * IQR)
upper_bound = Q3 + (1.5 * IQR)

print("\nORDER VALUE OUTLIER BOUNDARIES")
print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)

# Identify potential outliers
order_value_outliers = df_clean[
    (df_clean["order_value_inr"] < lower_bound) |
    (df_clean["order_value_inr"] > upper_bound)
].copy()

# Count potential outliers
outlier_count = len(order_value_outliers)

# Calculate outlier percentage
outlier_percentage = round(
    outlier_count / len(df_clean) * 100, 2
)

print("\nORDER VALUE OUTLIER ANALYSIS")
print("Total Outliers:", outlier_count)
print("Outlier Percentage:", outlier_percentage, "%")

# Display the highest order values
print("\nTop 10 Highest Order Values:")
print(
    order_value_outliers[
        ["order_id", "order_value_inr"]
    ].sort_values(
        by="order_value_inr",
        ascending=False
    ).head(10)
)

print("\nOUTLIER ORDER DETAILS")

print(
    order_value_outliers[
        [
            "order_id",
            "restaurant_name",
            "city",
            "order_value_inr",
            "delivery_fee_inr",
            "distance_km",
            "order_status",
            "quantity"
        ]
    ].sort_values(
        by="order_value_inr",
        ascending=False
    ).head(15)
)

# Outlier distribution by city
city_outlier_analysis = (
    order_value_outliers.groupby("city")
    .agg(
        outlier_orders=("order_id", "count"),
        average_order_value=("order_value_inr", "mean"),
        total_revenue=("order_value_inr", "sum")
    )
    .round(2)
    .sort_values(by="outlier_orders", ascending=False)
)

print("\nOUTLIER ANALYSIS BY CITY")
print(city_outlier_analysis)

# Outlier distribution by restaurant

restaurant_outlier_analysis = (
    order_value_outliers.groupby("restaurant_name")
    .agg(
        outlier_orders=("order_id", "count"),
        average_order_value=("order_value_inr", "mean"),
        total_revenue=("order_value_inr", "sum")
    )
    .round(2)
    .sort_values(by="outlier_orders", ascending=False)
)

print("\nOUTLIER ANALYSIS BY RESTAURANT")
print(restaurant_outlier_analysis)

# Investigate order value per item

order_value_outliers["value_per_item"] = (
    order_value_outliers["order_value_inr"]
    / order_value_outliers["quantity"]
).round(2)

print("\nORDER VALUE PER ITEM ANALYSIS")

print(
    order_value_outliers[
        [
            "order_id",
            "order_value_inr",
            "quantity",
            "value_per_item",
            "restaurant_name"
        ]
    ].sort_values(
        by="value_per_item",
        ascending=False
    ).head(15)
)


# Calculate value per item for all orders

df_clean["value_per_item"] = (
    df_clean["order_value_inr"] / df_clean["quantity"]
).round(2)

# Compare outlier and non-outlier orders

print("\nVALUE PER ITEM COMPARISON")

print("\nAll Orders:")
print(df_clean["value_per_item"].describe())

print("\nPotential Outlier Orders:")
print(order_value_outliers["value_per_item"].describe())


# Separate normal orders from potential outliers

normal_orders = df_clean[
    (df_clean["order_value_inr"] >= lower_bound) &
    (df_clean["order_value_inr"] <= upper_bound)
].copy()

# Compare average value per item

comparison = pd.DataFrame({
    "Normal Orders": normal_orders["value_per_item"].describe(),
    "Potential Outliers": order_value_outliers["value_per_item"].describe()
})

print("\nNORMAL ORDERS VS POTENTIAL OUTLIERS")
print(comparison.round(2))


# Part 2: Delivery Time Outlier Analysis

print("\nDELIVERY TIME DESCRIPTIVE STATISTICS")

print(df_clean["delivery_time_min"].describe())

delivery_Q1 = df_clean["delivery_time_min"].quantile(0.25)
delivery_Q3 = df_clean["delivery_time_min"].quantile(0.75)

delivery_IQR = delivery_Q3 - delivery_Q1

delivery_lower_bound = delivery_Q1 - (1.5 * delivery_IQR)
delivery_upper_bound = delivery_Q3 + (1.5 * delivery_IQR)

print("\nDELIVERY TIME OUTLIER BOUNDARIES")
print("Q1:", delivery_Q1)
print("Q3:", delivery_Q3)
print("IQR:", delivery_IQR)
print("Lower Bound:", delivery_lower_bound)
print("Upper Bound:", delivery_upper_bound)

# Identify potential delivery-time outliers
delivery_time_outliers = df_clean[
    (df_clean["delivery_time_min"] < delivery_lower_bound) |
    (df_clean["delivery_time_min"] > delivery_upper_bound)
].copy()

# Count potential outliers
delivery_outlier_count = len(delivery_time_outliers)

# Calculate outlier percentage
delivery_outlier_percentage = round(delivery_outlier_count / len(df_clean) * 100, 2)

print("\nDELIVERY TIME OUTLIER ANALYSIS")
print("Total Outliers:", delivery_outlier_count)
print("Outlier Percentage:", delivery_outlier_percentage, "%")

# Display 15 longest delivery times
print("\nTOP 15 LONGEST DELIVERY TIMES:")
print(
    delivery_time_outliers[
        ["order_id", "restaurant_name", "city",
         "delivery_time_min", "order_status"]
    ]
    .sort_values(by="delivery_time_min", ascending=False)
    .head(15)
)


# Filter only completed deliveries
delivered_data = df_clean[
    df_clean["order_status"] == "Delivered"
].copy()

# Calculate quartiles
delivery_Q1 = delivered_data["delivery_time_min"].quantile(0.25)
delivery_Q3 = delivered_data["delivery_time_min"].quantile(0.75)

# Calculate IQR and boundaries
delivery_IQR = delivery_Q3 - delivery_Q1

delivery_lower_bound = delivery_Q1 - (1.5 * delivery_IQR)
delivery_upper_bound = delivery_Q3 + (1.5 * delivery_IQR)

# Identify potential outliers
delivery_time_outliers = delivered_data[
    (delivered_data["delivery_time_min"] < delivery_lower_bound) |
    (delivered_data["delivery_time_min"] > delivery_upper_bound)
].copy()

# Calculate count and percentage
delivery_outlier_count = len(delivery_time_outliers)

delivery_outlier_percentage = round(
    delivery_outlier_count / len(delivered_data) * 100, 2
)

print("\nDELIVERED ORDERS - DELIVERY TIME OUTLIER ANALYSIS")
print("Total Outliers:", delivery_outlier_count)
print("Outlier Percentage:", delivery_outlier_percentage, "%")

print("\nTOP 15 LONGEST DELIVERED ORDERS:")
print(
    delivery_time_outliers[
        ["order_id", "restaurant_name", "city", "delivery_time_min"]
    ].sort_values(
        by="delivery_time_min", ascending=False
    ).head(15)
)

# Restaurant-wise outlier analysis

# Restaurant-wise delivery time outlier analysis

restaurant_delivery_outliers = (
    delivery_time_outliers.groupby("restaurant_name").agg(
        total_outlier_order = ("order_id", "count"),
        average_delivery_time = ("delivery_time_min", "mean")
    ).sort_values(by="total_outlier_order", ascending=False)
)

restaurant_delivery_outliers["average_delivery_time"] = (
    restaurant_delivery_outliers["average_delivery_time"].round(2)
)

print("\nRESTAURANT-WISE DELIVERY TIME OUTLIERS")
print(restaurant_delivery_outliers)

# Calculate total delivered orders for each restaurant

restaurant_total_deliveries = (
    delivered_data.groupby("restaurant_name").agg(
        total_delivered_orders = ("order_id", "count")
    )
)

# Combine outlier counts with total delivered orders
restaurant_delivery_outliers = restaurant_delivery_outliers.join(
    restaurant_total_deliveries
)

# Calculate outlier percentage

restaurant_delivery_outliers["outlier_percentage"] = (
    restaurant_delivery_outliers["total_outlier_order"] /
    restaurant_delivery_outliers["total_delivered_orders"] * 100
).round(2)

restaurant_delivery_outliers = restaurant_delivery_outliers.sort_values(
    by="outlier_percentage",
    ascending=False
)

print("\nRESTAURANT-WISE DELIVERY TIME OUTLIER PERCENTAGE")
print(restaurant_delivery_outliers)

# Delivery time outlier analysis by city

city_wise_delivery_outlier = (
    delivery_time_outliers.groupby("city").agg(
        total_city_outliers=("order_id", "count"),
        average_delivery_time=("delivery_time_min", "mean")
    ).sort_values(
        by="total_city_outliers",
        ascending=False
    )
)

city_wise_delivery_outlier["average_delivery_time"] = (
    city_wise_delivery_outlier["average_delivery_time"].round(2)
)

print(city_wise_delivery_outlier)

city_total_deliveries = (delivered_data.groupby("city").agg(
    total_delivered_orders = ("order_id", "count") 
)
)

city_wise_delivery_outlier = city_wise_delivery_outlier.join(city_total_deliveries)

city_wise_delivery_outlier["outlier_percentage"] = (city_wise_delivery_outlier["total_city_outliers"] / 
                                                    city_wise_delivery_outlier["total_delivered_orders"] * 100).round(2)

city_wise_delivery_outlier = city_wise_delivery_outlier.sort_values(
    by="outlier_percentage",
    ascending=False
)

print("\nCITY-WISE DELIVERY TIME OUTLIER ANALYSIS")
print(city_wise_delivery_outlier)


# Part 3: Preparation Time Outlier Analysis

print("\nPREPARATION TIME DESCRIPTIVE STATISTICS")
print(df_clean["prep_time_min"].describe())

prep_Q1 = delivered_data["prep_time_min"].quantile(0.25)
prep_Q3 = delivered_data["prep_time_min"].quantile(0.75)
prep_IQR = prep_Q3 - prep_Q1
prep_lower_bound = prep_Q1 - (1.5 * prep_IQR)
prep_upper_bound = prep_Q3 + (1.5 * prep_IQR)

print(prep_Q1)
print(prep_Q3)
print(prep_IQR)
print(prep_lower_bound)
print(prep_upper_bound)

prep_time_outliers = delivered_data[(delivered_data["prep_time_min"] < prep_lower_bound) | 
                                    (delivered_data["prep_time_min"] > prep_upper_bound)].copy()


prep_outlier_count = len(prep_time_outliers)

prep_outlier_percentage = round(prep_outlier_count / len(delivered_data) * 100, 2)

print(prep_time_outliers)
print(prep_outlier_count)
print(prep_outlier_percentage)

restaurant_wise_prep_outliers = prep_time_outliers.groupby("restaurant_name").agg(
    total_outlier_order = ("order_id", "count"),
    Average_preparation_time = ("prep_time_min", "mean")
    )

print(restaurant_wise_prep_outliers)

restaurant_total_deliveries = (delivered_data.groupby("restaurant_name").agg(
    total_delivered_orders = ("order_id", "count")
))

restaurant_wise_prep_outliers = restaurant_wise_prep_outliers.join(restaurant_total_deliveries)

restaurant_wise_prep_outliers["outlier_percentage"] = (restaurant_wise_prep_outliers["total_outlier_order"] /
                                                             restaurant_wise_prep_outliers["total_delivered_orders"] * 100
                                                             )

restaurant_wise_prep_outliers = restaurant_wise_prep_outliers.round(2).sort_values(
    by="outlier_percentage",
    ascending=False
)

print("\nRESTAURANT-WISE PREPARATION TIME OUTLIER ANALYSIS")
print(restaurant_wise_prep_outliers)

# City-wise preparation-time outlier analysis

total_city_outliers = prep_time_outliers.groupby("city").agg(
    total_city_outliers = ("order_id", "count"),
    avg_preparation_time = ("prep_time_min", "mean")
)


city_delivered_orders = delivered_data.groupby("city").agg(
    total_delivered_orders = ("order_id","count")
)

total_city_outliers = total_city_outliers.join(city_delivered_orders)


total_city_outliers["outlier_percentage"] = (total_city_outliers["total_city_outliers"] /
                                             total_city_outliers["total_delivered_orders"] * 100).round(2)

total_city_outliers = total_city_outliers.sort_values(
    by="outlier_percentage",
    ascending=False
)

print(total_city_outliers)

print("\nDISTANCE DESCRIPTIVE STATISTICS")
print(delivered_data["distance_km"].describe())

# Calculate IQR boundaries

distance_Q1 = delivered_data["distance_km"].quantile(0.25)
distance_Q3 = delivered_data["distance_km"].quantile(0.75)
distance_IQR = distance_Q3 - distance_Q1
distance_lower_bound = distance_Q1 - (1.5 * distance_IQR)
distance_upper_bound = distance_Q3 + (1.5 * distance_IQR)

print(distance_Q1)
print(distance_Q3)
print(distance_IQR)
print(distance_lower_bound)
print(distance_upper_bound)

distance_outliers = delivered_data[
    (delivered_data["distance_km"] < distance_lower_bound) |
     (delivered_data["distance_km"] > distance_upper_bound)
].copy()

print(distance_outliers)

# Calculate distance outlier count
distance_outlier_count = len(distance_outliers)

# Calculate percentage of distance outliers
valid_distance_count = delivered_data["distance_km"].notna().sum()

distance_outlier_percentage = round(
    distance_outlier_count / valid_distance_count * 100, 2
)

# Display results
print("\nDISTANCE OUTLIER ANALYSIS")
print("Total Distance Outliers:", distance_outlier_count)
print("Distance Outlier Percentage:", distance_outlier_percentage, "%")

# Restaurant-wise distance outlier analysis

restaurant_distance_outliers = distance_outliers.groupby("restaurant_name").agg(
    total_outlier_order = ("order_id", "count"),
    average_distance = ("distance_km", "mean")
)
# Calculate total delivered orders per restaurant
restaurant_total_deliveries = delivered_data.groupby("restaurant_name").agg(
    total_delivered_orders = ("order_id", "count")
)

# Join both datasets
restaurant_distance_outliers = restaurant_distance_outliers.join(restaurant_total_deliveries)

restaurant_distance_outliers["outlier_percentage"] = (
    restaurant_distance_outliers["total_outlier_order"] / restaurant_distance_outliers["total_delivered_orders"] * 100
).round(2)

restaurant_distance_outliers = restaurant_distance_outliers.sort_values(by="outlier_percentage",
                                                                        ascending=False)

print("\nRESTAURANT-WISE DISTANCE OUTLIER ANALYSIS")
print(restaurant_distance_outliers)

# City-wise distance outlier analysis

city_distance_outliers = distance_outliers.groupby("city").agg(
    total_delivered_outliers = ("order_id", "count"),
    city_average_distance = ("distance_km", "mean")
)

city_total_distance = delivered_data.groupby("city").agg(
    total_valid_distance_orders = ("distance_km", "count")
)

city_distance_outliers = city_distance_outliers.join(city_total_distance)

city_distance_outliers["outlier_percentage"] = (city_distance_outliers["total_delivered_outliers"] /
                                                city_distance_outliers["total_valid_distance_orders"] * 100).round(2)

city_distance_outliers = city_distance_outliers.sort_values(
    by="outlier_percentage",
    ascending=False
)

print(city_distance_outliers)

print(delivered_data["order_value_inr"].describe())

# Order Value Outlier Analysis

order_value_Q1 = delivered_data["order_value_inr"].quantile(0.25)
order_value_Q3 = delivered_data["order_value_inr"].quantile(0.75)
order_value_IQR = order_value_Q3 - order_value_Q1
order_value_lower_bound  = order_value_Q1 - (1.5 * order_value_IQR)
order_value_upper_bound = order_value_Q3 + (1.5 * order_value_IQR)

print(order_value_Q1)
print(order_value_Q3)
print(order_value_IQR)
print(order_value_lower_bound)
print(order_value_upper_bound)

# Identify order value outliers

# Identify order value outliers

order_value_outliers = delivered_data[
    (delivered_data["order_value_inr"] < order_value_lower_bound) |
    (delivered_data["order_value_inr"] > order_value_upper_bound)
].copy()

# Calculate total outlier orders
total_outlier_orders = len(order_value_outliers)

# Calculate outlier percentage
outlier_percentage_delivered_order = round(
    total_outlier_orders / len(delivered_data) * 100, 2
)

print("Total Order Value Outliers:", total_outlier_orders)
print("Order Value Outlier Percentage:", outlier_percentage_delivered_order, "%")

#Restaurant-wise order value outlier analysis

restaurant_wise_order_outliers = order_value_outliers.groupby("restaurant_name").agg(
    total_outlier_orders = ("order_id", "count"),
    average_order_value = ("order_value_inr", "mean")
)

restaurant_wise_total_order = delivered_data.groupby("restaurant_name").agg(
    total_restaurant_orders = ("order_id", "count")
)

restaurant_wise_order_outliers = restaurant_wise_order_outliers.join(restaurant_wise_total_order)

restaurant_wise_order_outliers["order_outliers"] = (restaurant_wise_order_outliers["total_outlier_orders"] /
                                                    restaurant_wise_order_outliers["total_restaurant_orders"] * 100).round(2)

restaurant_wise_order_outliers = restaurant_wise_order_outliers.sort_values(
    by="order_outliers",
    ascending=False
)

print(restaurant_wise_order_outliers)

# City-wise order value outlier analysis

city_wise_order_outliers = order_value_outliers.groupby("city").agg(
    total_outlier_order = ("order_id", "count"),
    average_order_value = ("order_value_inr", "mean")
)

city_wise_delivered_order = delivered_data.groupby("city").agg(
    total_delivered_orders = ("order_id", "count")
)

city_wise_order_outliers = city_wise_order_outliers.join(city_wise_delivered_order)

city_wise_order_outliers["outlier_percentage"] = (city_wise_order_outliers["total_outlier_order"] /
                                                  city_wise_order_outliers["total_delivered_orders"] * 100).round(2)

city_wise_order_outliers = city_wise_order_outliers.sort_values(
    by="outlier_percentage",
    ascending=False
)

print(city_wise_order_outliers)

# DELIVERY FEE DESCRIPTIVE STATISTICS

print("\nDELIVERY FEE DESCRIPTIVE STATISTICS")
print(delivered_data["delivery_fee_inr"].describe())

# Calculate IQR boundaries

delivery_fee_Q1 = delivered_data["delivery_fee_inr"].quantile(0.25)
delivery_fee_Q3 = delivered_data["delivery_fee_inr"].quantile(0.75)

delivery_fee_IQR = delivery_fee_Q3 - delivery_fee_Q1

delivery_fee_lower_bound = delivery_fee_Q1 - (1.5 * delivery_fee_IQR)
delivery_fee_upper_bound = delivery_fee_Q3 + (1.5 * delivery_fee_IQR)

print(delivery_fee_Q1)
print(delivery_fee_Q3)
print(delivery_fee_IQR)
print(delivery_fee_lower_bound)
print(delivery_fee_upper_bound)

# Identify delivery fee outliers

delivery_fee_outliers = delivered_data[
    (delivered_data["delivery_fee_inr"] < delivery_fee_lower_bound) |
    (delivered_data["delivery_fee_inr"] > delivery_fee_upper_bound)
].copy()

print(delivery_fee_outliers)

# Calculate total outlier count

delivery_fee_outlier_count = len(delivery_fee_outliers)

# Calculate valid delivery fee records
valid_delivery_fee_count = delivered_data["delivery_fee_inr"].notna().sum()

# Calculate outlier percentage

delivery_fee_outlier_percentage = round(
    delivery_fee_outlier_count / valid_delivery_fee_count * 100, 2
)

print("\nDELIVERY FEE OUTLIER ANALYSIS")
print("Total Delivery Fee Outliers:", delivery_fee_outlier_count)
print("Delivery Fee Outlier Percentage:", delivery_fee_outlier_percentage, "%")

# DELIVERY TIME DESCRIPTIVE STATISTICS

print("\nDELIVERY TIME DESCRIPTIVE STATISTICS")

print(delivered_data["delivery_time_min"].describe())

# Calculate IQR boundaries

delivery_time_Q1 = delivered_data["delivery_time_min"].quantile(0.25)
delivery_time_Q3 = delivered_data["delivery_time_min"].quantile(0.75)

delivery_time_IQR = delivery_time_Q3 - delivery_time_Q1

delivery_time_lower_bound = delivery_time_Q1 - (1.5 * delivery_time_IQR)
delivery_time_upper_bound = delivery_time_Q3 + (1.5 * delivery_time_IQR)

print(delivery_time_Q1)
print(delivery_time_Q3)
print(delivery_time_IQR)
print(delivery_time_lower_bound)
print(delivery_time_upper_bound)

# Identify delivery time outliers

delivery_time_outliers = delivered_data[
    (delivered_data["delivery_time_min"] < delivery_time_lower_bound) |
    (delivered_data["delivery_time_min"] > delivery_time_upper_bound)
].copy()

# Calculate total outlier count

delivery_time_outlier_count = len(delivery_time_outliers)

# Calculate outlier percentage

delivery_time_outlier_percentage = round(
    delivery_time_outlier_count / len(delivered_data) * 100, 2
)

# Display results

print("\nDELIVERY TIME OUTLIER ANALYSIS")
print("Total Delivery Time Outliers:", delivery_time_outlier_count)
print("Delivery Time Outlier Percentage:", delivery_time_outlier_percentage, "%")

print(delivery_time_outliers)

# Restaurant-wise delivery time outlier analysis

restaurant_wise_delivery_outliers = delivery_time_outliers.groupby("restaurant_name").agg(
    total_outlier_orders=("order_id", "count"),
    average_delivery_time=("delivery_time_min", "mean")
)

# Calculate total delivered orders per restaurant

restaurant_total_deliveries = delivered_data.groupby("restaurant_name").agg(
    total_delivered_orders=("order_id", "count")
)

# Join both datasets

restaurant_wise_delivery_outliers = restaurant_wise_delivery_outliers.join(
    restaurant_total_deliveries
)

# Calculate outlier percentage

restaurant_wise_delivery_outliers["outlier_percentage"] = (
    restaurant_wise_delivery_outliers["total_outlier_orders"] /
    restaurant_wise_delivery_outliers["total_delivered_orders"] * 100
).round(2)

# Sort by outlier percentage

restaurant_wise_delivery_outliers = restaurant_wise_delivery_outliers.round(2).sort_values(
    by="outlier_percentage",
    ascending=False
)

print("\nRESTAURANT-WISE DELIVERY TIME OUTLIER ANALYSIS")
print(restaurant_wise_delivery_outliers)

# City-wise delivery time outlier analysis

city_wise_delivery_outliers = delivery_time_outliers.groupby("city").agg(
    total_outlier_orders=("order_id", "count"),
    average_delivery_time=("delivery_time_min", "mean")
)

# Calculate total delivered orders per city

city_total_deliveries = delivered_data.groupby("city").agg(
    total_delivered_orders=("order_id", "count")
)

# Join both datasets

city_wise_delivery_outliers = city_wise_delivery_outliers.join(
    city_total_deliveries
)

# Calculate outlier percentage

city_wise_delivery_outliers["outlier_percentage"] = (
    city_wise_delivery_outliers["total_outlier_orders"] /
    city_wise_delivery_outliers["total_delivered_orders"] * 100
).round(2)

# Sort by outlier percentage

city_wise_delivery_outliers = city_wise_delivery_outliers.sort_values(
    by="outlier_percentage",
    ascending=False
)

print("\nCITY-WISE DELIVERY TIME OUTLIER ANALYSIS")
print(city_wise_delivery_outliers)

# Investigate order value outliers

print("\nHIGHEST ORDER VALUE OUTLIERS")

print(
    order_value_outliers.sort_values(
        by="order_value_inr",
        ascending=False
    ).head(10)
)

print("\nLOWEST ORDER VALUE OUTLIERS")

print(
    order_value_outliers.sort_values(
        by="order_value_inr",
        ascending=True
    ).head(10)
)

print("Upper Bound:", order_value_upper_bound)

print("Total Outliers:", len(order_value_outliers))

print(
    order_value_outliers[
        order_value_outliers["order_value_inr"] <= order_value_upper_bound
    ][["order_id", "order_value_inr"]]
)

print(
    order_value_outliers.sort_values(
        by="order_value_inr",
        ascending=True
    )[["order_id", "order_value_inr"]].head(10)
)

print(
    order_value_outliers.sort_values(
        by="order_value_inr",
        ascending=False
    )[
        [
            "order_id",
            "restaurant_name",
            "city",
            "quantity",
            "order_value_inr",
            "discount_inr",
            "value_per_item"
        ]
    ].head(10)
)

# Investigate highest order value outliers

print("\nHIGHEST ORDER VALUE OUTLIER INVESTIGATION")

print(
    order_value_outliers.sort_values(
        by="order_value_inr",
        ascending=False
    )[
        [
            "order_id",
            "customer_id",
            "restaurant_name",
            "city",
            "quantity",
            "order_value_inr",
            "value_per_item"
        ]
    ].head(15)
)

# Quantity distribution among order value outliers

outlier_quantity_distribution = (
    order_value_outliers["quantity"]
    .value_counts()
    .sort_index()
)

print("\nOUTLIER QUANTITY DISTRIBUTION")
print(outlier_quantity_distribution)

print("\nOUTLIER QUANTITY STATISTICS")
print(order_value_outliers["quantity"].describe())

# Compare item prices: outlier orders vs all delivered orders

print("\nAVERAGE ITEM PRICE COMPARISON")

print(
    "Average item price in outlier orders:",
    round(order_value_outliers["value_per_item"].mean(), 2)
)

print(
    "Average item price across delivered orders:",
    round(delivered_data["value_per_item"].mean(), 2)
)

print(
    "Median item price in outlier orders:",
    round(order_value_outliers["value_per_item"].median(), 2)
)

print(
    "Median item price across delivered orders:",
    round(delivered_data["value_per_item"].median(), 2)
)

# Average order value among outliers by restaurant

restaurant_outlier_value_analysis = (
    order_value_outliers.groupby("restaurant_name")
    .agg(
        outlier_orders=("order_id", "count"),
        average_order_value=("order_value_inr", "mean"),
        average_item_price=("value_per_item", "mean")
    )
    .round(2)
    .sort_values(
        by="average_order_value",
        ascending=False
    )
)

print("\nRESTAURANT-WISE OUTLIER VALUE ANALYSIS")
print(restaurant_outlier_value_analysis)

# Investigate highest delivery time outliers

print("\nHIGHEST DELIVERY TIME OUTLIERS")

print(
    delivery_time_outliers.sort_values(
        by="delivery_time_min",
        ascending=False
    )[
        [
            "order_id",
            "restaurant_name",
            "city",
            "distance_km",
            "prep_time_min",
            "delivery_time_min",
            "promised_delivery_min"
        ]
    ].head(15)
)

delivery_time_outliers_analysis = delivery_time_outliers.copy()

delivery_time_outliers_analysis["delivery_difference"] = (
    delivery_time_outliers_analysis["delivery_time_min"] -
    delivery_time_outliers_analysis["promised_delivery_min"]
)

print("\nDELIVERY TIME VS PROMISED DELIVERY TIME")

print(
    delivery_time_outliers_analysis[
        [
            "order_id",
            "restaurant_name",
            "city",
            "delivery_time_min",
            "promised_delivery_min",
            "delivery_difference"
        ]
    ].sort_values(
        by="delivery_difference",
        ascending=False
    )
)

# Categorise delivery performance

delivery_time_outliers_analysis["delivery_status"] = (
    delivery_time_outliers_analysis["delivery_difference"]
    .apply(
        lambda x: "Late" if x > 0
        else "On Time" if x == 0
        else "Early"
    )
)

delivery_performance = (delivery_time_outliers_analysis["delivery_status"].value_counts())

print("\nDELIVERY PERFORMANCE OF TIME OUTLIERS")
print(delivery_performance)

# Compare delivery time outliers with all delivered orders

print("\nDELIVERY OUTLIER COMPARISON")

print("\nAverage distance:")
print("Outliers:",
      round(delivery_time_outliers["distance_km"].mean(), 2))
print("All delivered:",
      round(delivered_data["distance_km"].mean(), 2))

print("\nAverage preparation time:")
print("Outliers:",
      round(delivery_time_outliers["prep_time_min"].mean(), 2))
print("All delivered:",
      round(delivered_data["prep_time_min"].mean(), 2))

# Distance vs delivery time analysis

distance_delivery_analysis = delivered_data.groupby(
    pd.cut(delivered_data["distance_km"], bins=5)
).agg(
    total_orders = ("order_id", "count"),
    average_distance = ("distance_km", "mean"),
    average_delivery_time = ("delivery_time_min", "mean"),
    average_prep_time = ("prep_time_min", "mean")
).round(2)

print("\nDISTANCE VS DELIVERY TIME ANALYSIS")
print(distance_delivery_analysis)

# Correlation between distance and delivery time

distance_time_correlation = delivered_data[
    ["distance_km", "delivery_time_min", "prep_time_min"]
].corr()

print("\nDISTANCE AND DELIVERY TIME CORRELATION")
print(distance_time_correlation)

# DISTANCE OUTLIER ANALYSIS

print("\nDISTANCE DESCRIPTIVE STATISTICS")

print(delivered_data["distance_km"].describe())

# Calculate IQR boundaries

distance_Q1 = delivered_data["distance_km"].quantile(0.25)
distance_Q3 = delivered_data["distance_km"].quantile(0.75)

distance_IQR = distance_Q3 - distance_Q1

distance_lower_bound = distance_Q1 - (1.5 * distance_IQR)
distance_upper_bound = distance_Q3 + (1.5 * distance_IQR)

print("\nDISTANCE IQR ANALYSIS")
print("Q1:", distance_Q1)
print("Q3:", distance_Q3)
print("IQR:", distance_IQR)
print("Lower Bound:", distance_lower_bound)
print("Upper Bound:", distance_upper_bound)

# Identify distance outliers

distance_outliers = delivered_data[
    delivered_data["distance_km"] > distance_upper_bound
].copy()

# Calculate total outlier count

distance_outlier_count = len(distance_outliers)

# Calculate valid distance records

valid_distance_count = delivered_data["distance_km"].count()

# Calculate outlier percentage

distance_outlier_percentage = round(
    distance_outlier_count / valid_distance_count * 100, 2
)

# Display results

print("\nDISTANCE OUTLIER ANALYSIS")
print("Total Distance Outliers:", distance_outlier_count)
print("Distance Outlier Percentage:", distance_outlier_percentage, "%")

print("\nHIGHEST DISTANCE OUTLIERS")
print(
    distance_outliers.sort_values(
        by="distance_km",
        ascending=False
    ).head(10)
)

# Restaurant-wise distance outlier analysis

restaurant_wise_distance_outliers = (
    distance_outliers.groupby("restaurant_name")
    .agg(
        total_outlier_orders=("order_id", "count"),
        average_distance=("distance_km", "mean")
    )
    .round(2)
)

# Total delivered orders per restaurant
restaurant_total_deliveries = (
    delivered_data.groupby("restaurant_name")
    .agg(
        total_delivered_orders=("order_id", "count")
    )
)

# Join both datasets
restaurant_wise_distance_outliers = (
    restaurant_wise_distance_outliers.join(
        restaurant_total_deliveries
    )
)

# Calculate outlier percentage
restaurant_wise_distance_outliers["outlier_percentage"] = (
    restaurant_wise_distance_outliers["total_outlier_orders"]
    / restaurant_wise_distance_outliers["total_delivered_orders"]
    * 100
).round(2)

# Sort by outlier percentage
restaurant_wise_distance_outliers = (
    restaurant_wise_distance_outliers.sort_values(
        by="outlier_percentage",
        ascending=False
    )
)

# Display results
print("\nRESTAURANT-WISE DISTANCE OUTLIER ANALYSIS")
print(restaurant_wise_distance_outliers)

# City-wise distance outlier analysis

city_wise_distance_outliers = (
    distance_outliers.groupby("city")
    .agg(
        total_outlier_orders=("order_id", "count"),
        average_distance=("distance_km", "mean")
    )
    .round(2)
)

# Total delivered orders per city
city_total_deliveries = (
    delivered_data.groupby("city")
    .agg(
        total_delivered_orders=("order_id", "count")
    )
)

# Join both datasets
city_wise_distance_outliers = (
    city_wise_distance_outliers.join(city_total_deliveries)
)

# Calculate outlier percentage
city_wise_distance_outliers["outlier_percentage"] = (
    city_wise_distance_outliers["total_outlier_orders"]
    / city_wise_distance_outliers["total_delivered_orders"]
    * 100
).round(2)

# Sort by outlier percentage
city_wise_distance_outliers = (
    city_wise_distance_outliers.sort_values(
        by="outlier_percentage",
        ascending=False
    )
)

print("\nCITY-WISE DISTANCE OUTLIER ANALYSIS")
print(city_wise_distance_outliers)

# OUTLIER SUMMARY REPORT

outlier_summary = pd.DataFrame([
    {
        "variable": "order_value_inr",
        "valid_records": delivered_data["order_value_inr"].notna().sum(),
        "outlier_count": len(order_value_outliers)       
    },
    {
        "variable": "delivery_time_min",
        "valid_records": delivered_data["delivery_time_min"].notna().sum(),
        "outlier_count": len(delivery_time_outliers)
    },
    {
        "variable": "prep_time_min",
        "valid_records": delivered_data["prep_time_min"].notna().sum(),
        "outlier_count": len(prep_time_outliers)
    },
    {
        "variable": "distance_km",
        "valid_records": delivered_data["distance_km"].notna().sum(),
        "outlier_count": len(distance_outliers)
    },
    {
        "variable": "delivery_fee_inr",
        "valid_records": delivered_data["delivery_fee_inr"].notna().sum(),
        "outlier_count": len(delivery_fee_outliers)
    }
])

# Calculate outlier percentage
outlier_summary["outlier_percentage"] = (outlier_summary["outlier_count"] / outlier_summary["valid_records"]
                                         * 100).round(2)

# Add treatment decision
outlier_summary["treatment_decision"] = "Investigate before modifying"

# Display summary

print("\nOUTLIER SUMMARY REPORT")
print(outlier_summary)

# Calculate total orders per restaurant
restaurant_total_orders = (
    df_clean.groupby("restaurant_name")
    .agg(total_orders=("order_id", "count"))
)

# Merge total orders with outlier analysis
restaurant_outlier_analysis = restaurant_outlier_analysis.merge(
    restaurant_total_orders,
    on="restaurant_name"
)

# Calculate outlier percentage
restaurant_outlier_analysis["outlier_percentage"] = (
    restaurant_outlier_analysis["outlier_orders"]
    / restaurant_outlier_analysis["total_orders"] * 100
).round(2)

# Sort by outlier percentage
restaurant_outlier_analysis = restaurant_outlier_analysis.sort_values(
    by="outlier_percentage",
    ascending=False
)

print("\nRESTAURANT-WISE OUTLIER PERCENTAGE")
print(restaurant_outlier_analysis)

# Count only records with valid order values
valid_order_data = df_clean[
    df_clean["order_value_inr"].notna()
]

city_total_orders = (
    valid_order_data.groupby("city")
    .agg(total_orders=("order_id", "count"))
)

# Merge with city outlier analysis
city_outlier_analysis = city_outlier_analysis.merge(
    city_total_orders,
    on="city"
)

# Calculate outlier percentage
city_outlier_analysis["outlier_percentage"] = (
    city_outlier_analysis["outlier_orders"]
    / city_outlier_analysis["total_orders"] * 100
).round(2)

# Sort by percentage
city_outlier_analysis = city_outlier_analysis.sort_values(
    by="outlier_percentage",
    ascending=False
)

print("\nCITY-WISE OUTLIER PERCENTAGE")
print(city_outlier_analysis)


print("\nTOP 15 HIGH-VALUE ORDERS — INVESTIGATION")

top_15_outliers = (
    order_value_outliers[
        [
            "order_id",
            "restaurant_name",
            "city",
            "order_value_inr",
            "quantity",
            "value_per_item",
            "order_status"
        ]
    ]
    .sort_values(
        by="order_value_inr",
        ascending=False
    )
    .head(15)
)

print(top_15_outliers.to_string(index=False))


normal_orders = df_clean[
    ~df_clean["order_id"].isin(order_value_outliers["order_id"])
]

print("\nOUTLIER VS NORMAL ORDER COMPARISON")

print("Outlier Orders:")
print("Count:", len(order_value_outliers))
print("Average Order Value:",
      round(order_value_outliers["order_value_inr"].mean(), 2))
print("Median Order Value:",
      round(order_value_outliers["order_value_inr"].median(), 2))

print("\nNormal Orders:")
print("Count:", len(normal_orders))
print("Average Order Value:",
      round(normal_orders["order_value_inr"].mean(), 2))
print("Median Order Value:",
      round(normal_orders["order_value_inr"].median(), 2))

print("\nOUTLIER DATAFRAME VERIFICATION")

print("Total outlier records:", len(order_value_outliers))
print("Top 15 records:", len(top_15_outliers))
print("Total cleaned records:", len(df_clean))
print("Normal orders:", len(normal_orders))