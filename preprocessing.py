import re
import nltk
import pandas as pd

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Load stopwords
stop_words = set(stopwords.words("english"))

# Initialize stemmer
stemmer = PorterStemmer()



def preprocess_text(text):

    text = str(text).lower()

    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', ' ', text)

    # Remove email addresses
    text = re.sub(r'\S+@\S+', ' ', text)

    # Replace special characters with spaces
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    # Tokenization
    words = text.split()

    # Remove stopwords
    words = [word for word in words if word not in stop_words]

    # Stemming
    words = [stemmer.stem(word) for word in words]

    return " ".join(words)



# Test preprocessing
if __name__ == "__main__":

    sample = "Congratulations! You have won a FREE prize of $1000."

    cleaned_text = preprocess_text(sample)

    print("Original Message:")
    print(sample)

    print("\nPreprocessed Message:")
    print(cleaned_text)