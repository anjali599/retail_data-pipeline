import pandas as pd

# Extract
df = pd.read_csv('data/orders.csv')

print("Original Data:")
print(df)

# Transform

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove missing values
df.dropna(inplace=True)

# Create new column
df['total_amount'] = df['price'] * df['quantity']

# Convert date
df['order_date'] = pd.to_datetime(df['order_date'])

print("\nCleaned Data:")
print(df)

# Load
df.to_csv('data/cleaned_orders.csv', index=False)

print("\nETL process completed successfully!")