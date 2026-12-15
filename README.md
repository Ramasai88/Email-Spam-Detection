# Email & SMS Spam Detection using NLP, Machine Learning & Email Authentication

An interactive **Email and SMS Spam Detection** system built with
Python, Natural Language Processing (NLP), scikit-learn, and Streamlit.

The project combines two complementary approaches:

1.  **Content-based spam detection:** uses text preprocessing, TF-IDF
    feature extraction, and a trained Naive Bayes machine-learning model
    to classify SMS and email message bodies as **Spam** or **Ham**.
2.  **Email authentication analysis:** inspects SPF, DKIM, and DMARC
    authentication results reported in uploaded `.eml` email headers and
    combines those indicators with the machine-learning result.

> **Important:** This is an educational and demonstration project, not a
> production email-security gateway. Model predictions and
> authentication indicators are signals, not guarantees that a message
> is safe or malicious.

## Key Features

-   Classifies both SMS messages and email message bodies as Spam or
    Ham.
-   Uses a shared text-preprocessing pipeline: lowercase conversion,
    removal of non-alphabetic characters, stop-word removal, and Porter
    stemming.
-   Converts text into numerical features using TF-IDF.
-   Displays the model-estimated spam probability score.
-   Accepts original `.eml` files for email analysis.
-   Extracts readable plain-text or HTML email bodies.
-   Displays SPF, DKIM, and DMARC results found in the email's
    authentication headers.
-   Combines the content-model prediction and email authentication
    indicators into security findings.
-   Generates a downloadable email security report.
-   Provides an interactive Streamlit application.

## Dataset Used

The model was developed using two types of datasets:

  Dataset                                                    Records / messages
  -------------------------------------------------------- --------------------
  SMS spam dataset, after cleaning and duplicate removal                  5,169
  Enron email dataset, before cleaning                                   33,716
  Combined dataset, after deduplication                                  35,631
  Combined dataset, after preprocessing                                  35,615

The combined processed dataset contains approximately **35.6K message
records** from SMS and email sources.

### Training and testing split

The combined dataset was split into training and testing sets:

  Split                  Records
  -------------------- ---------
  Training set (80%)      28,492
  Testing set (20%)        7,123
  Total                   35,615

The model used up to **10,000 TF-IDF features** in the recorded training
run. Counts and results can change if the datasets, cleaning process,
split, or model configuration are changed.

## Model and Reported Evaluation

The recorded combined-dataset model uses **TF-IDF + Naive Bayes**.

  Evaluation item             Recorded result
  ------------------------- -----------------
  Accuracy                         **95.13%**
  Training records                     28,492
  Testing records                       7,123
  Maximum TF-IDF features              10,000

### Confusion matrix

``` text
                 Predicted
                 Ham   Spam
Actual Ham       3848   236
Actual Spam       111  2928
```

These are the project's recorded evaluation results, not a guarantee of
future performance. The recorded subset evaluation also showed that
performance differed between email and SMS, so the overall accuracy
should not be interpreted as identical performance on both types of
messages. Evaluate each message type separately when extending or
deploying the project.

## Email Authentication Protocols

In addition to checking the email body with the NLP model, the
application displays three widely used email authentication mechanisms:

### 1. SPF --- Sender Policy Framework

SPF is a domain-based mechanism that allows a domain owner to specify
which mail servers are authorized to send email for that domain. The
application displays the SPF result reported in the email's
`Authentication-Results` header.

### 2. DKIM --- DomainKeys Identified Mail

DKIM uses a digital signature associated with the sending domain to help
verify that a message is associated with that domain and that signed
content has not been altered. The application displays the DKIM result
reported in the email's `Authentication-Results` header.

### 3. DMARC --- Domain-based Message Authentication, Reporting and Conformance

DMARC builds on SPF and DKIM and lets a domain publish a policy for
handling messages that fail authentication and alignment checks. The
application displays the DMARC result reported in the email's
`Authentication-Results` header.

### Important implementation limitation

The current application **reads and interprets SPF, DKIM, and DMARC
results from the supplied email headers**. It does not independently
perform DNS lookups, validate the trustworthiness of the receiving
server's `Authentication-Results` header, or cryptographically verify
DKIM signatures.

A PASS result does not prove that an email's content is harmless. A
malicious or compromised sender can still send unwanted content from an
authenticated domain.

### Does SMS use SPF, DKIM, or DMARC?

No. SPF, DKIM, and DMARC are email authentication mechanisms; they are
not SMS authentication protocols. In this project, SMS messages are
classified using their text content and the NLP/TF-IDF machine-learning
pipeline. The same content-based classifier is also applied to extracted
email bodies. The email authentication checks are an additional analysis
layer for `.eml` files.

## How This Project Goes Beyond a Basic Spam Classifier

A basic or beginner-level spam detection project commonly trains a model
on one dataset, often SMS only, and accepts text input to return a
Spam/Ham label.

This project extends that workflow in several ways:

  -----------------------------------------------------------------------
  Area                    Basic project           This project
  ----------------------- ----------------------- -----------------------
  Input sources           Often one message type  SMS messages and email
                                                  bodies

  Dataset                 Often one dataset       SMS and Enron email
                                                  data combined

  Text processing         Basic cleaning          Stop-word removal and
                                                  stemming in a reusable
                                                  preprocessing pipeline

  Text representation     May use simple counts   TF-IDF feature
                                                  extraction

  Classification          A single Spam/Ham       Shared trained
                          prediction              classifier for SMS and
                                                  extracted email text

  Email analysis          Often not included      Parses `.eml` files and
                                                  extracts readable
                                                  message content

  Authentication analysis Often not included      Displays SPF, DKIM, and
                                                  DMARC results from
                                                  email headers

  Reporting               Displays a label        Combines model and
                                                  authentication findings
                                                  and offers a
                                                  downloadable report

  Interface               Often a command-line    Interactive Streamlit
                          script or simple form   application
  -----------------------------------------------------------------------

### Project level

The project is best described as an **intermediate-level academic /
portfolio project** rather than a basic introductory classifier. Its
additional scope comes from combining multiple datasets and message
types, implementing an NLP preprocessing and model pipeline, evaluating
the classifier, parsing email files, displaying email authentication
indicators, and integrating the workflows into a web application.

It is **not yet a production-grade or advanced enterprise security
system**. For that level, further work would be needed, such as
independent and trusted authentication verification, robust
sender/domain reputation checks, adversarial testing, larger real-world
evaluations, monitoring, and secure deployment.

## Technology Stack

-   **Python** --- application and model development
-   **Streamlit** --- interactive web interface
-   **pandas / NumPy** --- dataset handling
-   **scikit-learn** --- TF-IDF and machine-learning workflow
-   **NLTK** --- stop words and Porter stemming
-   **Naive Bayes** --- text classification model
-   **joblib** --- saving and loading the trained model
-   **Python email package** --- parsing `.eml` messages and headers

## Project Structure

``` text
Email-Spam-Detection/
├── app.py                       # Streamlit application
├── preprocessing.py             # Text preprocessing
├── email_authentication.py      # Reads email authentication results
├── model_training.py             # Model training workflow
├── model_evaluation.py           # Model evaluation
├── test_model.py                 # Manual model testing
├── data_analysis.py              # Dataset analysis
├── combine_datasets.py           # Dataset preparation/combination
├── inspect_email_dataset.py      # Dataset inspection
├── requirements.txt              # Python dependencies
├── models/
│   └── spam_model.pkl            # Saved model and TF-IDF vectorizer
├── spam.csv                      # SMS dataset (if included)
├── enron_spam_data.csv           # Email dataset (if included)
├── combined_dataset.csv          # Combined dataset (if included)
├── cleaned_spam.csv              # Processed dataset (if included)
└── README.md
```

The exact files in your repository may vary depending on which datasets
and generated artifacts you choose to publish.

## Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/<your-username>/<your-repository>.git
cd Email-Spam-Detection
```

Replace the URL with your GitHub repository URL.

### 2. Create and activate a virtual environment

**Windows (Command Prompt):**

``` bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

``` bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Download NLTK stopwords

If the NLTK stopwords corpus is not already installed:

``` bash
python -c "import nltk; nltk.download('stopwords')"
```

### 5. Check the trained model

Make sure this file exists:

``` text
models/spam_model.pkl
```

The application loads the trained model and TF-IDF vectorizer from this
file. If it is not included in your repository, prepare the datasets and
run the project's training workflow.

### 6. Run the application

``` bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal, usually
`http://localhost:8501`.

## How to Use

### SMS / message classification

1.  Open the Streamlit application.
2.  Enter an SMS or email message in the message input area.
3.  Select **Check Message**.
4.  Review the Spam/Ham prediction, model-estimated spam score, and
    preprocessed text.

### Email analysis

1.  Save or export an email in the original `.eml` format.
2.  Upload the `.eml` file in the email authentication section.
3.  Select **Analyze Email Authentication**.
4.  Review the extracted email information and email-body prediction.
5.  Review the SPF, DKIM, and DMARC results shown by the application.
6.  Download the combined security report if needed.

## Suggested `.gitignore`

``` gitignore
__pycache__/
*.py[cod]
venv/
.venv/
.streamlit/secrets.toml
.vscode/
.DS_Store
Thumbs.db

# Review private/local email files before committing
*.eml
```

Review dataset licenses and redistribution terms before uploading
datasets. Do not commit private emails, credentials, or confidential
information. If datasets or model files are too large for GitHub,
document how to obtain or generate them rather than committing them
blindly.

## Future Improvements

-   Evaluate SMS and email performance separately and improve weaker
    areas.
-   Add more representative and diverse training data.
-   Tune preprocessing and model parameters using validation data.
-   Add precision, recall, F1-score, and confusion-matrix visualizations
    to the dashboard.
-   Add automated tests for preprocessing, model predictions, and `.eml`
    parsing.
-   Independently verify email authentication using trusted DNS and
    cryptographic validation rather than relying only on parsed headers.
-   Add sender/domain reputation analysis and phishing URL detection.
-   Deploy the application securely for demonstration.

## Disclaimer

This project is intended for learning, demonstration, and research
purposes. It is not a production-grade email or SMS security service.
Predictions can be wrong, and authentication results shown from message
headers are not independently verified by the current implementation. Do
not use this application as the sole basis for security decisions.

## Author

**Your Name**

-   GitHub: `https://github.com/<your-username>`
-   Project: `https://github.com/<your-username>/<your-repository>`
