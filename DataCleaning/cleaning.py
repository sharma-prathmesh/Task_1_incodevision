import pandas as pd

print("Loading data...")
df = pd.read_csv("data_raw.csv")

print("Original Data:")
print(df)

# Fix numbers
df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')

# Fill missing values
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].median(), inplace=True)
df['Gender'].fillna('Unknown', inplace=True)

# Remove duplicate rows
df = df.drop_duplicates()

# Fix date
df['JoinDate'] = pd.to_datetime(df['JoinDate'], errors='coerce')

# Clean text
df['Gender'] = df['Gender'].str.lower()
df['Name'] = df['Name'].str.title()

# Save clean data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaned Data Saved as cleaned_data.csv")
print(df)
