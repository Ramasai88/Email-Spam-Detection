
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from preprocessing import preprocess_text
# --------------------------------
# 1. Load the dataset
# --------------------------------

df = pd.read_csv("spam.csv", encoding="latin-1")

print("DATASET LOADED SUCCESSFULLY!")
print("-" * 40)

# --------------------------------
# 2. Display dataset information
# --------------------------------

print("\nFirst 5 records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

# --------------------------------
# 3. Reconstruct message column
# --------------------------------

message_columns = [
    "v2",
    "Unnamed: 2",
    "Unnamed: 3",
    "Unnamed: 4"
]

df["message"] = df[message_columns].fillna("").astype(str).apply(
    lambda row: ",".join(
        value for value in row if value.strip()
    ),
    axis=1
)

df["label"] = df["v1"].str.strip().str.lower()

# Keep only required columns
df = df[["label", "message"]]

print("\nCleaned dataset:")
print(df.head())

# --------------------------------
# 4. Check missing values
# --------------------------------

print("\nMissing values:")
print(df.isnull().sum())

# --------------------------------
# 5. Check duplicate records
# --------------------------------

print("\nDuplicate records:")
print(df.duplicated().sum())

# --------------------------------
# 6. Remove duplicates
# --------------------------------

df = df.drop_duplicates().reset_index(drop=True)

print("\nDataset shape after removing duplicates:")
print(df.shape)

# --------------------------------
# 7. Check class distribution
# --------------------------------

print("\nSpam and Ham distribution:")
print(df["label"].value_counts())

# --------------------------------
# 8. Apply text preprocessing
# --------------------------------

df["cleaned_message"] = df["message"].apply(preprocess_text)

print("\nOriginal and Cleaned Messages:")
print(df[["message", "cleaned_message"]].head(10))

# Save cleaned dataset
df.to_csv("cleaned_spam.csv", index=False)

print("\nCleaned dataset saved successfully!")

# --------------------------------
# 9. Visualize class distribution
# --------------------------------

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="label",
    hue="label",
    palette="Set2",
    legend=False
)

plt.title("Spam vs Ham Message Distribution")
plt.xlabel("Message Category")
plt.ylabel("Number of Messages")

plt.tight_layout()
plt.savefig("class_distribution.png")

plt.show()




