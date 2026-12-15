def calculate_food_bill(quantity, price):
    food_bill = quantity * price
    return food_bill

print(calculate_food_bill(5, 250))

print(calculate_food_bill(2, 180))
print(calculate_food_bill(4, 120))
print(calculate_food_bill(3, 250))

orders = [
    (2, 180),
    (4, 120),
    (3, 250)
]

for quantity, price in orders:
    print(calculate_food_bill(quantity, price))

orders = [
    (2, 180),
    (4, 120),
    (3, 250),
    (5, 300)
]

total_revenue = 0
total_orders = 0
greater_order = 0
for quantity, price in orders:
    bill = calculate_food_bill(quantity, price)
    total_revenue += bill
    total_orders += 1

    if bill >= 500:
        greater_order += 1

    
print(total_revenue)
print(total_orders)
print(greater_order)

bill = [1200, 750, 300, 500]

def classify_order(bill):
    for bills in bill:
        if bills >= 1000:
            print(f"{bills} - High Value")
        elif bills >= 500:
            print(f"{bills} - Medium Value")
        else:
            print(f"{bills} - Low Value")

classify_order(bill)

print("Analyze_Order")
bills = [250, 600, 1200, 450, 1800, 750, 300]

def analyze_order():
    high_orders = 0
    medium_orders = 0
    low_orders = 0
    total_revenue = 0
    for bill in bills:
        total_revenue += bill
        if bill >= 1000:            
            high_orders += 1
        elif bill >= 500:
            medium_orders += 1
        else:
            low_orders += 1


    print("Food Delivery Order Analysis")
    print("----------------------------")
    print("High Value Orders:", high_orders)
    print("Medium Value Orders:", medium_orders)
    print("Low Value Orders:", low_orders)
    print("Total Revenue: ₹", total_revenue)

analyze_order()

from data_cleaning import order_frequency_pct
from visualizations import plot_customer_frequency


# Generate customer frequency chart
#plot_customer_frequency(order_frequency_pct)


from data_cleaning import order_frequency_pct, customer_analysis, city_delay_analysis, restaurant_analysis, restaurant_analysis, df_clean, restaurant_delivery_outliers, city_wise_delivery_outlier
from visualizations import plot_customer_frequency, plot_top_customers, plot_city_delay, plot_restaurant_performance, plot_restaurant_delay_percentage, plot_order_value_outliers, plot_restaurant_delivery_outliers, plot_city_delivery_outliers

# Visualization 1
# plot_customer_frequency(order_frequency_pct)

# Visualization 2
# plot_top_customers(customer_analysis)

# Visialization 3
#plot_city_delay(city_delay_analysis)

# visualization 4
#plot_restaurant_performance(restaurant_analysis)

# visualization 5
# plot_restaurant_delay_percentage(restaurant_analysis)

# order_value_outlier
plot_order_value_outliers(df_clean)

# restaurant_delivery_outlier
# plot_restaurant_delivery_outliers(restaurant_delivery_outliers)

#City-wise delivery time outlier
#plot_city_delivery_outliers(city_wise_delivery_outlier)