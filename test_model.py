
import joblib

from preprocessing import preprocess_text

# --------------------------------
# 1. Load trained model
# --------------------------------

saved_data = joblib.load("models/spam_model.pkl")

model = saved_data["model"]
tfidf = saved_data["tfidf"]

print("SPAM DETECTION MODEL LOADED SUCCESSFULLY!")

# --------------------------------
# 2. Take message from user
# --------------------------------

message = input("\nEnter a message to check: ")

# --------------------------------
# 3. Preprocess message
# --------------------------------

cleaned_message = preprocess_text(message)

# --------------------------------
# 4. Convert message into TF-IDF
# --------------------------------

message_tfidf = tfidf.transform([cleaned_message])

# --------------------------------
# 5. Predict message
# --------------------------------

prediction = model.predict(message_tfidf)

# --------------------------------
# 6. Display result
# --------------------------------

print("\nOriginal Message:")
print(message)

print("\nCleaned Message:")
print(cleaned_message)

print("\nPrediction:")

if prediction[0] == "spam":
    print("🚨 SPAM MESSAGE!")
else:
    print("✅ HAM MESSAGE (Not Spam)")
