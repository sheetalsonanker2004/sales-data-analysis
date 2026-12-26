"""Sales data analysis: cleaning, exploratory analysis (EDA) and charts."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 1. Load
df = pd.read_csv("data/sales_raw.csv")
print("Raw rows:", len(df))

# 2. Clean
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
df["city"] = df["city"].str.strip().str.title()
print("Missing quantities:", df["quantity"].isna().sum())
df = df.dropna(subset=["quantity"])          # quantity cannot be guessed safely
df["quantity"] = df["quantity"].astype(int)
df["order_date"] = pd.to_datetime(df["order_date"])
df["revenue"] = df["quantity"] * df["unit_price"]
df["month"] = df["order_date"].dt.strftime("%Y-%m")
df.to_csv("data/sales_clean.csv", index=False)
print("Clean rows:", len(df))

# 3. Explore
print(df[["quantity", "unit_price", "revenue"]].describe().round(1))
print("Total revenue:", df["revenue"].sum())

# 4. Summaries and charts
def chart(column, title, file, kind="bar", sort=True):
    data = df.groupby(column)["revenue"].sum()
    if sort:
        data = data.sort_values(ascending=False)
    print("\n", data)
    ax = data.plot(kind=kind, title=title, figsize=(8, 4.5), color="#c2185b")
    ax.set_ylabel("Revenue (INR, millions)")
    ax.set_xlabel("")
    ax.yaxis.set_major_formatter(lambda v, _: f"{v / 1e6:.1f}")
    ax.set_ylim(bottom=0)
    plt.tight_layout()
    plt.savefig(f"images/{file}", dpi=120)
    plt.close()

chart("month", "Monthly Revenue", "monthly_revenue.png", kind="line", sort=False)
chart("city", "Revenue by City", "revenue_by_city.png")
chart("category", "Revenue by Category", "revenue_by_category.png")
chart("product", "Revenue by Product", "revenue_by_product.png")
