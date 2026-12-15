
import pandas as pd
import joblib
import os

from preprocessing import preprocess_text

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# --------------------------------
# 1. Load Combined Dataset
# --------------------------------

print("Loading combined dataset...")

df = pd.read_csv("combined_dataset.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# --------------------------------
# 2. Clean and Prepare Data
# --------------------------------

df = df.dropna(subset=["label", "message"])

df["label"] = df["label"].str.lower().str.strip()
df["message"] = df["message"].astype(str)

# Preprocess messages
print("\nPreprocessing messages...")

df["cleaned_message"] = df["message"].apply(preprocess_text)

# Remove empty messages
df = df[df["cleaned_message"].str.strip() != ""]

# Prepare features and labels
X = df["cleaned_message"]
y = df["label"]
source = df["source"]

print("\nFinal dataset shape:", df.shape)

# --------------------------------
# 3. Split Dataset
# --------------------------------

print("\nSplitting dataset...")

X_train, X_test, y_train, y_test, source_train, source_test = train_test_split(
    X,
    y,
    source,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

# --------------------------------
# 4. TF-IDF Vectorization
# --------------------------------

print("\nConverting text into TF-IDF features...")

tfidf = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1, 2)
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("TF-IDF conversion completed!")
print("Training features:", X_train_tfidf.shape)
print("Testing features:", X_test_tfidf.shape)

# --------------------------------
# 5. Train Naive Bayes Model
# --------------------------------

print("\nTraining Naive Bayes model...")

model = MultinomialNB()

model.fit(X_train_tfidf, y_train)

print("Model training completed!")

# --------------------------------
# 6. Make Predictions
# --------------------------------

y_pred = model.predict(X_test_tfidf)

# --------------------------------
# 7. Evaluate Model
# --------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nOverall Model Accuracy:")
print(f"{accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# --------------------------------
# 8. Evaluate Email and SMS Separately
# --------------------------------

print("\nPerformance by Message Source:")

y_test_reset = y_test.reset_index(drop=True)
source_test_reset = source_test.reset_index(drop=True)

for message_source in ["Email", "SMS"]:

    mask = source_test_reset == message_source

    print(f"\n{message_source} Results:")

    print(
        classification_report(
            y_test_reset[mask],
            y_pred[mask],
            zero_division=0
        )
    )

# --------------------------------
# 9. Save Trained Model
# --------------------------------

os.makedirs("models", exist_ok=True)

joblib.dump(
    {
        "model": model,
        "tfidf": tfidf
    },
    "models/spam_model.pkl"
)

print("\nNew model saved successfully!")
print("Location: models/spam_model.pkl")
