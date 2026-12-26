# Sales Data Analysis

Cleaning and analysing one year of sales data with **Python (Pandas, Matplotlib)** and a basic **Excel** dashboard.

> **Note:** the dataset is synthetic sample data created for practice (`make_sample_data.py`). It is not real company data.

## Questions
1. How does revenue change month by month?
2. Which city, category and product bring in the most revenue?

## Cleaning steps
- Removed 10 duplicate rows
- Fixed inconsistent city names (extra spaces and lower case)
- Dropped 15 orders with a missing quantity
- Added `revenue` (quantity x unit price) and `month` columns

## Findings (485 clean orders)
- Total revenue: INR 18,941,600
- Top city: Hyderabad (INR 5,230,300)
- Top category: Electronics (about 77% of revenue)
- Top product: Laptop (INR 10,665,000)
- Best month: April 2025; lowest: March 2025

![Monthly revenue](images/monthly_revenue.png)
![Revenue by city](images/revenue_by_city.png)
![Revenue by category](images/revenue_by_category.png)
![Revenue by product](images/revenue_by_product.png)

## Run it
    pip install -r requirements.txt
    python make_sample_data.py
    python analysis.py
    python make_dashboard.py

Open `sales_dashboard.xlsx` to see the Excel dashboard.
