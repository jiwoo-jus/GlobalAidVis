import pandas as pd
import json

# Load the data
df = pd.read_csv('aiddata-countries-only.csv')

# Get top 20 donors by total commitment amount
top_donors = df.groupby('donor')['commitment_amount_usd_constant'].sum().nlargest(20)
print("Top 20 Donors:")
print(top_donors)
print("\n")

# Get top 10 recipients by total commitment amount
top_recipients = df.groupby('recipient')['commitment_amount_usd_constant'].sum().nlargest(10)
print("Top 10 Recipients:")
print(top_recipients)
print("\n")

# Get top 5 purposes
top_purposes = df.groupby('coalesced_purpose_name')['commitment_amount_usd_constant'].sum().nlargest(5)
print("Top 5 Purposes:")
print(top_purposes)
print("\n")

# Filter data for top donors and recipients
filtered_df = df[df['donor'].isin(top_donors.index) & df['recipient'].isin(top_recipients.index)]

# Save filtered data for visualizations
filtered_df.to_csv('filtered_data.csv', index=False)

# Create summary statistics
summary = {
    'top_donors': top_donors.to_dict(),
    'top_recipients': top_recipients.to_dict(),
    'top_purposes': top_purposes.to_dict(),
    'year_range': [int(df['year'].min()), int(df['year'].max())],
    'total_transactions': len(filtered_df)
}

print("Summary statistics:")
print(json.dumps(summary, indent=2))
print(f"Filtered data contains {len(filtered_df)} transactions")
print(f"Year range: {df['year'].min()} - {df['year'].max()}")
