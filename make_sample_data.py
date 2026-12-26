"""Creates the SAMPLE (synthetic) sales data used in this project."""
import pandas as pd, numpy as np
rng = np.random.default_rng(42)
products = {"Laptop": ("Electronics", 45000), "Phone": ("Electronics", 18000),
            "Headphones": ("Accessories", 2000), "Keyboard": ("Accessories", 1200),
            "Chair": ("Furniture", 5500), "Desk": ("Furniture", 8500)}
rows = []
for i in range(500):
    name = rng.choice(list(products))
    category, price = products[name]
    date = pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 365)))
    rows.append([1001 + i, date.date(), str(rng.choice(["Hyderabad", "Bengaluru", "Chennai", "Pune"])),
                 category, str(name), int(rng.integers(1, 6)), price])
df = pd.DataFrame(rows, columns=["order_id", "order_date", "city", "category", "product", "quantity", "unit_price"])
# Add common data problems on purpose, so they can be cleaned
df.loc[rng.choice(500, 15, replace=False), "quantity"] = np.nan
dirty = rng.choice(500, 30, replace=False)
df.loc[dirty, "city"] = df.loc[dirty, "city"].str.lower() + " "
df = pd.concat([df, df.sample(10, random_state=1)], ignore_index=True)
df.to_csv("data/sales_raw.csv", index=False)
