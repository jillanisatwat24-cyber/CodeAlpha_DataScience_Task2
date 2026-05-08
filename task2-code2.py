# 1. Clean column names
df.columns = df.columns.str.strip()

# 2. Drop missing values
df = df.dropna()

# 3. Convert 'Date' to datetime
# Note: Dates are in 'DD-MM-YYYY' format based on inspection
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# 4. Sorting by date
df = df.sort_values(by='Date')

# Check again
print(df.info())
print(df.head())

# General trend over time
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x='Date', y='Estimated Unemployment Rate (%)', hue='Area')
plt.title('Unemployment Rate Trend in India (Rural vs Urban)')
plt.ylabel('Unemployment Rate (%)')
plt.xlabel('Date')
plt.grid(True)
plt.savefig('unemployment_trend.png')

# 5. Covid-19 Impact Analysis
# Lockdown in India started around late March 2020
lockdown_date = '2020-03-01'
df['Period'] = df['Date'].apply(lambda x: 'Before Lockdown' if x < pd.to_datetime(lockdown_date) else 'During/After Lockdown')

# Average Unemployment rate before and after lockdown
covid_impact = df.groupby('Period')['Estimated Unemployment Rate (%)'].mean().reset_index()
print("\nCovid Impact Comparison:")
print(covid_impact)

plt.figure(figsize=(8, 6))
sns.barplot(data=covid_impact, x='Period', y='Estimated Unemployment Rate (%)')
plt.title('Average Unemployment Rate: Before vs During Covid-19')
plt.ylabel('Average Unemployment Rate (%)')
plt.savefig('covid_impact_bar.png')

# Regional Analysis (Top 10 regions by average unemployment rate)
top_regions = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False).head(10).reset_index()
plt.figure(figsize=(10, 6))
sns.barplot(data=top_regions, x='Estimated Unemployment Rate (%)', y='Region', palette='viridis')
plt.title('Top 10 Regions with Highest Average Unemployment Rate')
plt.savefig('regional_unemployment.png')