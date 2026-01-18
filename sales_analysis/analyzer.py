import os
import pandas as pd
from helpers import calculate_total, format_currency

# Change to the sales_analysis folder
current_dir = os.getcwd()

# If not already in sales_analysis, find and navigate to it
if os.path.basename(current_dir) != 'sales_analysis':
    # Search current directory and parent directories
    search_dir = current_dir
    for _ in range(5):
        sales_analysis_path = os.path.join(search_dir, 'sales_analysis')
        if os.path.exists(sales_analysis_path):
            os.chdir(sales_analysis_path)
            break
        search_dir = os.path.dirname(search_dir)
        if search_dir == os.path.dirname(search_dir):  # Reached root
            break

# Check if we're in the right place
print("Current directory:", os.getcwd())


# Read data
df = pd.read_csv('data/sales.csv')

# Calculate total for each row
totals = []
for index, row in df.iterrows():
    total = calculate_total(row['quantity'], row['price'])
    totals.append(total)

# Add totals to our data
df['total'] = totals

# Display with formatted totals
print("Sales Data:")
for index, row in df.iterrows():
    formatted_total = format_currency(row['total'])
    print(f"{row['product']}: {formatted_total}")

# Show grand total
grand_total = df['total'].sum()
formatted_grand_total = format_currency(grand_total)
print(f"\nGrand Total: {formatted_grand_total}")