# **Superstore Sales and Profit Analysis**

## **1\. Problem Statement**

A U.S. retail company (Superstore) wanted to understand:

* Which **regions, categories, and customer segments** generate the highest profit?

* How **sales and profits** change over time (monthly and yearly trends)?

* Which **factors such as discount, ship mode, or region** influence profitability?

* Who are the **top customers** driving sales growth?

Goal: To analyze Superstore sales data and identify performance improvement areas through data-driven insights and Power BI visualizations.

## **2️. Collecting Relevant Data**

* **Dataset:** Sample Superstore Dataset (Kaggle)

* **Records:** 9,994

* **Attributes:** 21 columns including `Order Date`, `Sales`, `Profit`, `Category`, `Region`, `Segment`, and `Discount`.

* **Tools Used:** Python (for data cleaning & EDA), SQL (for validation queries), Power BI (for dashboard visualization).

## **3️. Data Cleaning & Preprocessing**

Performed using **Python (Pandas, NumPy)** and validated through **SQL queries.**

**Steps Taken:**

* Removed duplicates and confirmed no missing values.

* Converted **Order Date** and **Ship Date** to datetime format.

* Verified all **Ship Dates** occur after corresponding **Order Dates**.

* Extracted **Month** and **Year** from *Order Date* for time-series analysis.

* Checked categorical fields for consistency.

* Reviewed **Sales**, **Profit**, **Discount**, and **Quantity** for outliers.

Final Dataset Shape: (9,994 rows × 21 columns)

## **4️. Data Exploration (EDA)**

### **Regional Performance**

* **West region** had the **highest total profit (108K)**, followed by **East (92K)**.

* **Central region** performed the weakest (40K profit)

 Indicates strong sales concentration on the U.S. West Coast.

### **Category & Segment**

* **Technology** category generated the **highest profit (0.15M)**.

* **Office Supplies** followed (0.12M), while **Furniture** lagged behind (0.02M).

* **Consumer segment** dominated sales, contributing **\~50.56%** of total revenue.

### **Ship Mode**

* **Standard Class** accounted for **58.28%** of total sales, making it the most used delivery mode.

* Faster shipping modes (Same Day / First Class) had higher costs but didn’t significantly improve profit margins.

### **Monthly Sales Trend**

* Sales were **lowest in February (0.06M)** and **peaked in November (0.35M)** and **December (0.33M)**, reflecting **holiday season spikes**.

* Indicates clear **seasonality** in customer purchases.

### **Customer Insights**

* **Top 5 Customers by Sales:**

  1. Zuschuss Carroll – 8.0K

  2. Yana Sorensen – 6.7K

  3. Yoseph Carroll – 5.5K

  4. Xylona Preis – 2.4K

  5. Zuschuss Donatelli – 1.5K

These customers are major contributors and potential candidates for loyalty programs.

### **Time Series (Order Date Analysis)**

* Sales steadily increased from **2014 to 2018**.

* Notable spikes:

  * **2014:** 28K (bulk orders)

  * **2017:** 18K–15K during Q4

Overall trend shows consistent growth with year-end surges.

**5️. Selecting Features**

Based on the **client’s requirement** to study sales and profitability:  
 **Selected Columns:**  
 `Order Date`, `Ship Mode`, `Customer Name`, `Segment`, `Region`, `Category`, `Sales`, `Profit`, `Discount`, `Quantity`.

**Derived Features:**

* `Order Month` & `Order Year` : for seasonal and yearly trend analysis.

* `Profit Margin = Profit / Sales` : to measure profitability efficiency.

**6️. Building and Evaluating the Model (Quantitative Analysis)**

Although this project primarily focused on **descriptive analytics**, model-based statistical evaluation was done using Python.

**Analytical Models Built:**

* **Correlation Analysis:** Checked correlation between `Discount` and `Profit` → strong **negative correlation (-0.22)**, confirming higher discounts reduce profit.

* **Profit Margin Calculation:** Mean profit margin \~12%.

These analyses validated the **dashboard insights** and provided measurable business indicators.

## **7️. Validating & Interpreting the Data**

Validation was done using **SQL queries** :

* Verified regional sales and profit figures using SQL — results matched Power BI visuals.

* Confirmed yearly sales totals aligned with monthly aggregations.

* Reviewed high-value transactions and confirmed they were valid corporate bulk orders.

**Interpretation:**

* Profitability varies by region, with the **West** performing best.

* **Technology** products and **Consumer** segment drive the majority of revenue.

* **High discounts** are reducing profit margins and should be reviewed.  
  

**8️. Visualization and Reporting**

Created **two detailed dashboards in Power BI:**

### **Dashboard 1: Profitability Overview**

* **KPIs:** Total Sales (2.30M), Profit (0.29M),Profit Margin(1.20k) Quantity (38K), Avg Delivery Days (3.96)

* **Sales by Segment:** Consumer leads at 50.56%

* **Profit by Category:** Technology highest (0.15M)

* **Monthly Trend:** Sales peak in Nov–Dec

* **Profit by Region:** West \> East \> South \> Central

* **Top Customers:** Zuschuss Carroll (8K) highest contributor

**Dashboard 2: Regional & Time Series Analysis**

* **Map Visualization:** Highest profit concentration in **California**, **New York**, and **Texas**

* **Sales Over Time (2014–2018):** Steady growth with high-order spikes during festive seasons

 **Power BI Interactivity:**

* Filters by **Region** and **Category** allow dynamic insights.

* Trend lines and tooltips enhance data storytelling.

## **9️. Business Insights**

| Insight | Implication |
| ----- | ----- |
| West region contributes highest profit | Focus future campaigns and inventory on Western U.S. |
| Technology category performs best | Increase promotion and stock for Tech items |
| High discounts → reduced profit | Implement discount cap to protect margins |
| Consumer segment dominates | Design loyalty rewards for high-value customers |
| Nov–Dec sales surge | Plan logistics, stock, and staff in advance |

## **10\. Conclusion**

The analysis highlights how **region, product category, and discount strategy** influence Superstore’s profitability. Power BI visualizations made it easier to track key metrics and patterns interactively.This project provides a solid base for **predictive sales forecasting** and **data-driven decision-making** in retail operations.

## **11\. Author**

**Alfiya Shaikh**  
 *Data Science Major | Python | SQL | Power BI*  
 shk777.alfiya@gmail.com  
 🔗 [Github](https://github.com/AlfiyaShaikh70)

🔗 [LinkedIn](https://www.linkedin.com/in/alfiya-shaikh-6109b9246/)  

## **12\. License**

This project is licensed under the **MIT License**, you are free to use and adapt it with attribution.

