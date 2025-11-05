# 📊 Sales Data Analysis Challenge
# 🔹 Analyze sales data with your actual columns!

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

print("🔄 Starting Sales Data Analysis...")
print("=" * 60)

# Load the CSV file
try:
    df = pd.read_csv('sales_data.csv')
    print("✅ CSV file loaded successfully!")
    print(f"📊 Dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
except FileNotFoundError:
    print("❌ Error: sales_data.csv file not found!")
    print("💡 Please make sure the file is in the same folder as this script")
    exit()

# Display first few rows
print("\n📋 First 5 rows of the dataset:")
print(df.head())

# Data cleaning and preparation
print("\n" + "=" * 60)
print("🧹 DATA CLEANING AND PREPARATION")
print("=" * 60)

# Check for missing values
print(f"🔍 Missing values in each column:")
missing_data = df.isnull().sum()
for col, missing in missing_data.items():
    if missing > 0:
        print(f"   {col}: {missing} missing values")

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])
print(f"✅ Date column converted to datetime format")

# Display basic info about the dataset
print(f"\n📈 Dataset information:")
print(f"   Date range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")
print(f"   Sales Reps: {df['Sales Rep'].unique().tolist()}")
print(f"   Regions: {df['Region'].unique().tolist()}")
print(f"   Models: {df['Model'].unique().tolist()}")
print(f"   Colors: {df['Color'].unique().tolist()}")
print(f"   Total transactions: {len(df)}")

# Calculate key metrics
print("\n" + "=" * 60)
print("📊 CALCULATING KEY METRICS")
print("=" * 60)

# Total revenue (using 'Total' column)
total_revenue = df['Total'].sum()
print(f"💰 Total Revenue: ${total_revenue:,.2f}")

# Best-selling model (by quantity - using 'Number' column)
model_sales = df.groupby('Model')['Number'].sum().sort_values(ascending=False)
best_model = model_sales.index[0]
best_model_quantity = model_sales.iloc[0]

print(f"🏆 Best-selling Model: {best_model} ({best_model_quantity} units sold)")

# Best-selling color
color_sales = df.groupby('Color')['Number'].sum().sort_values(ascending=False)
best_color = color_sales.index[0]
best_color_quantity = color_sales.iloc[0]

print(f"🎨 Best-selling Color: {best_color} ({best_color_quantity} units sold)")

# Top sales rep
rep_sales = df.groupby('Sales Rep')['Total'].sum().sort_values(ascending=False)
top_rep = rep_sales.index[0]
top_rep_revenue = rep_sales.iloc[0]

print(f"👤 Top Sales Representative: {top_rep} (${top_rep_revenue:,.2f})")

# Best region
region_sales = df.groupby('Region')['Total'].sum().sort_values(ascending=False)
best_region = region_sales.index[0]
best_region_revenue = region_sales.iloc[0]

print(f"🌍 Best Performing Region: {best_region} (${best_region_revenue:,.2f})")

# Day with highest sales
daily_sales = df.groupby('Date')['Total'].sum().sort_values(ascending=False)
best_day = daily_sales.index[0]
best_day_revenue = daily_sales.iloc[0]

print(f"📅 Best Sales Day: {best_day.strftime('%Y-%m-%d')} (${best_day_revenue:,.2f})")

# Additional insights
avg_revenue_per_transaction = df['Total'].mean()
total_quantity_sold = df['Number'].sum()
avg_price_per_unit = df['Price / Unit'].mean()

print(f"📦 Total Quantity Sold: {total_quantity_sold} units")
print(f"💵 Average Revenue per Transaction: ${avg_revenue_per_transaction:,.2f}")
print(f"🏷️  Average Price per Unit: ${avg_price_per_unit:,.2f}")

# Generate visualizations
print("\n" + "=" * 60)
print("📈 GENERATING VISUALIZATIONS")
print("=" * 60)

# Set up the plotting style
plt.style.use('seaborn-v0_8')
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('📊 Sales Data Analysis Dashboard', fontsize=16, fontweight='bold')

# Plot 1: Revenue by Model
model_revenue = df.groupby('Model')['Total'].sum().sort_values(ascending=True)
axes[0, 0].barh(model_revenue.index, model_revenue.values, color='skyblue')
axes[0, 0].set_title('Total Revenue by Model')
axes[0, 0].set_xlabel('Revenue ($)')
for i, v in enumerate(model_revenue.values):
    axes[0, 0].text(v + 50, i, f'${v:,.0f}', va='center')

# Plot 2: Quantity Sold by Model
axes[0, 1].bar(model_sales.index, model_sales.values, color='lightgreen')
axes[0, 1].set_title('Quantity Sold by Model')
axes[0, 1].set_xlabel('Model')
axes[0, 1].set_ylabel('Quantity Sold')
axes[0, 1].tick_params(axis='x', rotation=45)
for i, v in enumerate(model_sales.values):
    axes[0, 1].text(i, v + 0.1, str(v), ha='center')

# Plot 3: Sales by Region
axes[0, 2].pie(region_sales.values, labels=region_sales.index, autopct='%1.1f%%', startangle=90)
axes[0, 2].set_title('Revenue Distribution by Region')

# Plot 4: Sales Rep Performance
rep_revenue = df.groupby('Sales Rep')['Total'].sum().sort_values(ascending=True)
axes[1, 0].barh(rep_revenue.index, rep_revenue.values, color='lightcoral')
axes[1, 0].set_title('Sales Representative Performance')
axes[1, 0].set_xlabel('Revenue ($)')
for i, v in enumerate(rep_revenue.values):
    axes[1, 0].text(v + 50, i, f'${v:,.0f}', va='center')

# Plot 5: Sales by Color
color_revenue = df.groupby('Color')['Total'].sum().sort_values(ascending=True)
axes[1, 1].barh(color_revenue.index, color_revenue.values, color='plum')
axes[1, 1].set_title('Revenue by Color')
axes[1, 1].set_xlabel('Revenue ($)')
for i, v in enumerate(color_revenue.values):
    axes[1, 1].text(v + 50, i, f'${v:,.0f}', va='center')

# Plot 6: Daily Sales Trend
daily_revenue = df.groupby('Date')['Total'].sum()
axes[1, 2].plot(daily_revenue.index, daily_revenue.values, marker='o', linewidth=2, markersize=6, color='orange')
axes[1, 2].set_title('Daily Revenue Trend')
axes[1, 2].set_xlabel('Date')
axes[1, 2].set_ylabel('Revenue ($)')
axes[1, 2].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('sales_analysis_charts.png', dpi=300, bbox_inches='tight')
print("✅ Charts saved as 'sales_analysis_charts.png'")

# Save results to text file
print("\n" + "=" * 60)
print("💾 SAVING RESULTS")
print("=" * 60)

summary_content = f"""
SALES ANALYSIS SUMMARY REPORT
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'=' * 60}

📊 DATASET OVERVIEW:
• Analysis Period: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}
• Total Transactions: {len(df):,}
• Sales Representatives: {', '.join(df['Sales Rep'].unique())}
• Regions: {', '.join(df['Region'].unique())}
• Models: {', '.join(df['Model'].unique())}
• Colors: {', '.join(df['Color'].unique())}

💰 KEY FINANCIAL METRICS:
• Total Revenue: ${total_revenue:,.2f}
• Total Quantity Sold: {total_quantity_sold:,} units
• Average Revenue per Transaction: ${avg_revenue_per_transaction:,.2f}
• Average Price per Unit: ${avg_price_per_unit:,.2f}

🏆 PERFORMANCE HIGHLIGHTS:
• Best-selling Model: {best_model} ({best_model_quantity:,} units)
• Best-selling Color: {best_color} ({best_color_quantity:,} units)
• Top Sales Representative: {top_rep} (${top_rep_revenue:,.2f})
• Best Performing Region: {best_region} (${best_region_revenue:,.2f})
• Highest Revenue Day: {best_day.strftime('%Y-%m-%d')} (${best_day_revenue:,.2f})

📈 MODEL PERFORMANCE:
{'-' * 30}
"""

# Add model performance details
for model in df['Model'].unique():
    model_data = df[df['Model'] == model]
    model_rev = model_data['Total'].sum()
    model_qty = model_data['Number'].sum()
    avg_model_price = model_data['Price / Unit'].mean()
    summary_content += f"• {model}: {model_qty:,} units, ${model_rev:,.2f} revenue (avg ${avg_model_price:,.2f}/unit)\n"

summary_content += f"\n👤 SALES REP PERFORMANCE:"
summary_content += f"\n{'-' * 30}"
for rep in df['Sales Rep'].unique():
    rep_data = df[df['Sales Rep'] == rep]
    rep_rev = rep_data['Total'].sum()
    rep_qty = rep_data['Number'].sum()
    summary_content += f"• {rep}: ${rep_rev:,.2f} revenue, {rep_qty:,} units sold\n"

summary_content += f"\n📋 Detailed data available in: sales_data.csv"
summary_content += f"\n📊 Charts saved as: sales_analysis_charts.png"

# Save to file
with open('sales_summary.txt', 'w') as file:
    file.write(summary_content)

print("✅ Summary saved to 'sales_summary.txt'")

# Display final results
print("\n" + "=" * 60)
print("🎉 ANALYSIS COMPLETE!")
print("=" * 60)
print(summary_content)

# Show the charts
print("\n📊 Displaying charts...")
plt.show()

print("\n✨ Analysis complete! Check these files:")
print("   📄 sales_summary.txt - Detailed analysis report")
print("   📊 sales_analysis_charts.png - Visual charts")
print("   📋 sales_data.csv - Original data")