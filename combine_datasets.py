
import pandas as pd

# --------------------------------
# 1. Load SMS dataset
# --------------------------------

sms_df = pd.read_csv("cleaned_spam.csv")

sms_df = sms_df[["label", "message"]].copy()

sms_df["label"] = sms_df["label"].str.lower().str.strip()
sms_df["message"] = sms_df["message"].fillna("").astype(str)

sms_df["source"] = "SMS"

# --------------------------------
# 2. Load Email dataset
# --------------------------------

email_df = pd.read_csv("enron_spam_data.csv")

# Combine email subject and body
email_df["Subject"] = email_df["Subject"].fillna("")
email_df["Message"] = email_df["Message"].fillna("")

email_df["message"] = (
    email_df["Subject"].astype(str) + " " +
    email_df["Message"].astype(str)
).str.strip()

email_df["label"] = email_df["Spam/Ham"].str.lower().str.strip()

email_df = email_df[["label", "message"]].copy()

email_df["source"] = "Email"

# --------------------------------
# 3. Combine SMS and Email
# --------------------------------

combined_df = pd.concat(
    [sms_df, email_df],
    ignore_index=True
)

print("Combined dataset before cleaning:")
print(combined_df.shape)

# --------------------------------
# 4. Remove empty messages
# --------------------------------

combined_df["message"] = combined_df["message"].fillna("").astype(str)

combined_df = combined_df[
    combined_df["message"].str.strip() != ""
]

# Keep only valid labels
combined_df = combined_df[
    combined_df["label"].isin(["spam", "ham"])
]

# --------------------------------
# 5. Remove exact duplicates
# --------------------------------

print("\nDuplicates before removal:")
print(combined_df.duplicated(subset=["label", "message"]).sum())

combined_df = combined_df.drop_duplicates(
    subset=["label", "message"]
)

# --------------------------------
# 6. Display final dataset
# --------------------------------

print("\nFinal combined dataset shape:")
print(combined_df.shape)

print("\nSpam and Ham Distribution:")
print(combined_df["label"].value_counts())

print("\nDataset source distribution:")
print(combined_df["source"].value_counts())

print("\nMissing values:")
print(combined_df.isnull().sum())

# --------------------------------
# 7. Save combined dataset
# --------------------------------

combined_df.to_csv("combined_dataset.csv", index=False)

print("\nCombined dataset saved successfully!")
