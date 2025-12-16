import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


# Load portfolio data
file_path = "data/portfolio_data.xlsx"
df = pd.read_excel(file_path)

# Calculate returns per asset
df["Absolute Return"] = df["Current Value"] - df["Invested Amount"]
df["Return %"] = (df["Absolute Return"] / df["Invested Amount"]) * 100

# Portfolio-level metrics
total_invested = df["Invested Amount"].sum()
current_value = df["Current Value"].sum()
total_return = current_value - total_invested
portfolio_return_pct = (total_return / total_invested) * 100

# Display results
print("\n--- Portfolio Summary ---")
print(f"Total Invested Amount: ₹{total_invested:,.2f}")
print(f"Current Portfolio Value: ₹{current_value:,.2f}")
print(f"Total Return: ₹{total_return:,.2f}")
print(f"Portfolio Return %: {portfolio_return_pct:.2f}%")

print("\n--- Asset-wise Data ---")
print(df.head())


import matplotlib.pyplot as plt

# Asset allocation
allocation = df.groupby("Asset Type")["Current Value"].sum()

# Plot allocation pie chart
plt.figure()
allocation.plot(kind="pie", autopct="%1.1f%%")
plt.title("Portfolio Allocation by Asset Type")
plt.ylabel("")

# Save chart image
chart_path = "reports/asset_allocation.png"
plt.savefig(chart_path)
plt.close()

print(f"\nAsset allocation chart saved at: {chart_path}")


# ---------------- PDF GENERATION (REPORTLAB) ----------------

pdf_path = "reports/Wealth_Portfolio_Report.pdf"

doc = SimpleDocTemplate(pdf_path, pagesize=A4)
styles = getSampleStyleSheet()
elements = []

# Title
elements.append(Paragraph("Wealth Portfolio Report", styles["Title"]))

# Summary
elements.append(Paragraph(f"Total Invested Amount: ₹{total_invested:,.2f}", styles["Normal"]))
elements.append(Paragraph(f"Current Portfolio Value: ₹{current_value:,.2f}", styles["Normal"]))
elements.append(Paragraph(f"Total Return: ₹{total_return:,.2f}", styles["Normal"]))
elements.append(Paragraph(f"Portfolio Return %: {portfolio_return_pct:.2f}%", styles["Normal"]))

elements.append(Paragraph("<br/>", styles["Normal"]))

# Allocation Chart
elements.append(Image("reports/asset_allocation.png", width=300, height=300))

elements.append(Paragraph("<br/>", styles["Normal"]))

# Table data
table_data = [df.columns.tolist()] + df.values.tolist()

table = Table(table_data)
table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
    ("GRID", (0,0), (-1,-1), 1, colors.black),
    ("ALIGN", (1,1), (-1,-1), "RIGHT")
]))

elements.append(table)

# Build PDF
doc.build(elements)

print(f"\nPDF report generated successfully at: {pdf_path}")
