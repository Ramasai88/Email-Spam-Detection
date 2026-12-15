
import pandas as pd

# Load the email dataset
df = pd.read_csv("enron_spam_data.csv")

# Display basic information
print("Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset Information:")
print(df.info())


print("\nSpam and Ham Distribution:")
print(df["Spam/Ham"].value_counts())

print("\nSpam and Ham Percentages:")
print(df["Spam/Ham"].value_counts(normalize=True) * 100)

print("\nDuplicate Emails:")
print(df.duplicated(subset=["Message"]).sum())
