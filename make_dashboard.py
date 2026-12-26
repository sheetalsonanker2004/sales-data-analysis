"""Builds a basic Excel dashboard (SUMIF formulas and charts)."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference

df = pd.read_csv("data/sales_clean.csv")
wb = Workbook()
dash = wb.active
dash.title = "Dashboard"
data = wb.create_sheet("Data")
data.append(list(df.columns))
for row in df.itertuples(index=False):
    data.append(list(row))
for i, width in enumerate([12, 14, 14, 14, 14, 10, 12, 12, 10], 1):
    data.column_dimensions[chr(64 + i)].width = width
data.freeze_panes = "A2"
data.auto_filter.ref = data.dimensions
last = len(df) + 1
col = {name: chr(65 + i) for i, name in enumerate(df.columns)}
rng = lambda n: f"Data!${col[n]}$2:${col[n]}${last}"

pink = PatternFill("solid", fgColor="C2185B")
dash["A1"] = "Sales Dashboard (sample data)"
dash["A1"].font = Font(name="Arial", size=16, bold=True, color="C2185B")
for r, (label, formula) in enumerate([("Total Revenue (INR)", f"=SUM({rng('revenue')})"),
        ("Total Orders", f"=COUNT({rng('order_id')})"),
        ("Average Order Value (INR)", "=B3/B4")], 3):
    dash.cell(r, 1, label).font = Font(name="Arial", bold=True)
    dash.cell(r, 2, formula).number_format = "#,##0"

row = 7
for n, column in enumerate(["city", "category", "product"]):
    for c, text in enumerate([column.title(), "Revenue (INR)"], 1):
        cell = dash.cell(row, c, text)
        cell.fill, cell.font = pink, Font(name="Arial", bold=True, color="FFFFFF")
    keys = sorted(df[column].unique())
    for k, key in enumerate(keys, 1):
        dash.cell(row + k, 1, key)
        dash.cell(row + k, 2, f"=SUMIF({rng(column)},A{row+k},{rng('revenue')})").number_format = "#,##0"
    ch = BarChart()
    ch.title, ch.width, ch.height = f"Revenue by {column.title()}", 16, 6.5
    ch.add_data(Reference(dash, min_col=2, min_row=row, max_row=row + len(keys)), titles_from_data=True)
    ch.set_categories(Reference(dash, min_col=1, min_row=row + 1, max_row=row + len(keys)))
    ch.legend, ch.roundedCorners, ch.title.overlay = None, False, False
    ch.x_axis.delete = ch.y_axis.delete = False
    dash.add_chart(ch, f"D{3 + n * 14}")
    row += len(keys) + 3
dash.column_dimensions["A"].width = 28
dash.column_dimensions["B"].width = 18
wb.save("sales_dashboard.xlsx")
