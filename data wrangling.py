import pandas as pd

# Load the raw data
df = pd.read_csv('data - data.csv')

print("=== BEFORE CLEANING ===")
print(df.shape)
print(df.isnull().sum())
print()

# 1. Fix the Date column
#    - Strip stray quote characters (e.g. "2020/12/01'")
#    - Convert to proper datetime (handles the odd "20201226" row too)
df['Date'] = df['Date'].astype(str).str.replace("'", "", regex=False)
df['Date'] = pd.to_datetime(df['Date'], format='mixed', errors='coerce')

# 2. Drop exact duplicate rows (the repeated 2020/12/12 row)
df = df.drop_duplicates()

# 3. Handle missing Date: drop that row since we can't reliably guess the date
df = df.dropna(subset=['Date'])

# 4. Handle missing Calories: fill with the column mean (rounded to 1 decimal)
mean_cal = round(df['Calories'].mean(), 1)
df['Calories'] = df['Calories'].fillna(mean_cal)

# 5. Handle the Duration outlier (450 vs normal 30-60 range)
#    Cap it at the max reasonable value instead of dropping the row
df.loc[df['Duration'] > 120, 'Duration'] = df['Duration'].median()

# 6. Filter rows: keep only rows with a sane Pulse range (sanity check)
df = df[(df['Pulse'] > 0) & (df['Pulse'] < 200)]

# 7. Create new columns
df['Calories_per_Minute'] = round(df['Calories'] / df['Duration'], 2)
df['Pulse_Range'] = df['Maxpulse'] - df['Pulse']
df['Intensity'] = df['Calories_per_Minute'].apply(
    lambda x: 'High' if x > 6 else ('Medium' if x > 4 else 'Low')
)

print("=== AFTER CLEANING ===")
print(df.shape)
print(df.isnull().sum())
print()
print(df.head(10))

# Save cleaned file
df.to_csv('data_cleaned.csv', index=False)
print("\nSaved to data_cleaned.csv")
