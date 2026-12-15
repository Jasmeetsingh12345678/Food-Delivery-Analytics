
import matplotlib.pyplot as plt
import seaborn as sns


def plot_customer_frequency(order_frequency_pct):

    # Set visualization style
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(12, 6))

    ax = sns.barplot(
        x=order_frequency_pct.index,
        y=order_frequency_pct.values
    )

    # Add percentage labels
    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f%%", padding=4)

    # Chart formatting
    plt.title(
        "Customer Order Frequency Distribution",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    plt.xlabel("Number of Orders per Customer", fontsize=12)
    plt.ylabel("Percentage of Customers (%)", fontsize=12)

    plt.ylim(0, order_frequency_pct.max() + 5)

    sns.despine()
    plt.tight_layout()
    plt.savefig(
    "images/customer_order_frequency.png",
    dpi=300,
    bbox_inches="tight"
    )
    plt.show()


def plot_top_customers(customer_analysis):

    # Select top 10 customers and arrange them in ascending order
    top_customers = customer_analysis.head(10).sort_values(
        by="total_spending",
        ascending=False
    )

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 7))

    # Create horizontal bar chart
    ax = sns.barplot(
        data=top_customers,
        x="total_spending",
        y=top_customers.index
    )

    # Add formatted spending labels
    for container in ax.containers:
        labels = [f"INR {value:,.0f}" for value in container.datavalues]
        ax.bar_label(
            container,
            labels=labels,
            padding=5
        )

    # Chart title and axis labels
    plt.title(
        "Top 10 Customers by Total Spending",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    plt.xlabel("Total Spending (INR)", fontsize=12)
    plt.ylabel("Customer ID", fontsize=12)

    # Provide space for value labels
    plt.xlim(0, top_customers["total_spending"].max() * 1.15)

    sns.despine()
    plt.tight_layout()
    plt.savefig(
    "images/top_10_customers.png",
    dpi=300,
    bbox_inches="tight"
    )
    plt.show()


def plot_city_delay(city_delay_analysis):

    # Set visualization style
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 7))

    # Create horizontal bar chart
    ax = sns.barplot(
        data=city_delay_analysis,
        x="delay_percentage",
        y=city_delay_analysis.index
    )

    # Add percentage labels
    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.2f%%",
            padding=5
        )

    # Add chart title
    plt.title(
        "Delayed Delivery Percentage by City",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    # Add axis labels
    plt.xlabel("Delayed Delivery Percentage (%)", fontsize=12)
    plt.ylabel("City", fontsize=12)

    # Provide space for percentage labels
    plt.xlim(0, city_delay_analysis["delay_percentage"].max() * 1.20)

    # Final formatting
    sns.despine()
    plt.tight_layout()
    plt.savefig(
        "images/city_wise_delivery_delay.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()


def plot_restaurant_performance(restaurant_analysis):

    # Sort restaurants by average delivery time
    restaurant_data = restaurant_analysis.sort_values(
        by="average_delivery_time",
        ascending=True
    )

    # Set visualization style
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 7))

    # Create horizontal bar chart
    ax = sns.barplot(
        data=restaurant_data,
        x="average_delivery_time",
        y=restaurant_data.index
    )

    # Add delivery time labels
    for container in ax.containers:
        labels = [
            f"{value:.2f} min"
            for value in container.datavalues
        ]

        ax.bar_label(
            container,
            labels=labels,
            padding=5
        )

    # Add chart title
    plt.title(
        "Average Delivery Time by Restaurant",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    # Add axis labels
    plt.xlabel("Average Delivery Time (Minutes)", fontsize=12)
    plt.ylabel("Restaurant", fontsize=12)

    # Provide space for labels
    plt.xlim(
        0,
        restaurant_data["average_delivery_time"].max() * 1.20
    )

    # Final formatting
    sns.despine()
    plt.tight_layout()
    plt.savefig(
        "images/restaurant_performance.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()

    
def plot_restaurant_delay_percentage(restaurant_analysis):

    # Sort restaurants by delay percentage
    restaurant_data = restaurant_analysis.sort_values(
        by="delay_percentage",
        ascending=True
    )

    # Set visualization style
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 7))

    # Create horizontal bar chart
    ax = sns.barplot(
        data=restaurant_data,
        x="delay_percentage",
        y=restaurant_data.index
    )

    # Add percentage labels
    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.2f%%",
            padding=5
        )

    # Add chart title
    plt.title(
        "Delayed Delivery Percentage by Restaurant",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    # Add axis labels
    plt.xlabel("Delayed Delivery Percentage (%)", fontsize=12)
    plt.ylabel("Restaurant", fontsize=12)

    # Provide space for labels
    plt.xlim(
        0,
        restaurant_data["delay_percentage"].max() * 1.20
    )

    # Final formatting
    sns.despine()
    plt.tight_layout()
    plt.savefig(
        "images/restaurant_delay_percentage.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()


def plot_order_value_outliers(df_clean):

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 6))

    sns.boxplot(
        x=df_clean["order_value_inr"]
    )

    plt.title(
        "Order Value Distribution and Potential Outliers",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    plt.xlabel("Order Value (INR)", fontsize=12)

    sns.despine()
    plt.tight_layout()
    plt.show()


def plot_restaurant_delivery_outliers(restaurant_delivery_outliers):

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 6))

    restaurant_delivery_outliers = restaurant_delivery_outliers.sort_values(
        by="outlier_percentage",
        ascending=True
    )

    ax = sns.barplot(
        data=restaurant_delivery_outliers,
        x="outlier_percentage",
        y="restaurant_name"
    )

    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.2f%%",
            padding=5
        )

    plt.title(
        "Restaurant-wise Delivery Time Outlier Percentage",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    plt.xlabel("Outlier Percentage (%)", fontsize=12)
    plt.ylabel("Restaurant", fontsize=12)

    plt.xlim(0, restaurant_delivery_outliers["outlier_percentage"].max() * 1.20)

    sns.despine()
    plt.tight_layout()
    plt.show()


def plot_city_delivery_outliers(city_wise_delivery_outlier):

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(12, 6))

    city_wise_delivery_outlier = city_wise_delivery_outlier.sort_values(
        by="outlier_percentage",
        ascending=True
    )

    ax = sns.barplot(
        data=city_wise_delivery_outlier,
        x="outlier_percentage",
        y="city"
    )

    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.2f%%",
            padding=5
        )

    plt.title(
        "City-wise Delivery Time Outlier Percentage",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    plt.xlabel("Outlier Percentage (%)", fontsize=12)
    plt.ylabel("City", fontsize=12)

    plt.xlim(
        0,
        city_wise_delivery_outlier["outlier_percentage"].max() * 1.20
    )

    sns.despine()
    plt.tight_layout()
    plt.show()


    

