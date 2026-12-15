import streamlit as st
import joblib
import re
from email import policy
from email.parser import BytesParser
from html import unescape

from pathlib import Path
from preprocessing import preprocess_text
from email_authentication import analyze_email_bytes

def extract_email_body(email_bytes):

    email_message = BytesParser(
        policy=policy.default
    ).parsebytes(email_bytes)

    body = ""

    if email_message.is_multipart():

        for part in email_message.walk():

            if part.get_content_type() == "text/plain":

                if part.get_content_disposition() == "attachment":
                    continue

                body = part.get_content()
                break

        # If plain text is unavailable, try HTML
        if not body:
            for part in email_message.walk():

                if (
                    part.get_content_type() == "text/html"
                    and part.get_content_disposition() != "attachment"
                ):
                    html_body = part.get_content()
                    body = re.sub(
                        r"<[^>]+>", " ", html_body
                    )
                    body = unescape(body)
                    break

    else:

        content = email_message.get_content()

        if email_message.get_content_type() == "text/html":
            body = re.sub(r"<[^>]+>", " ", content)
            body = unescape(body)
        else:
            body = content

    return body.strip()

# --------------------------------
# 1. Page configuration
# --------------------------------

st.set_page_config(
    page_title="Spam Detection AI",
    page_icon="📩",
    layout="wide"
)


# --------------------------------
# 2. Custom CSS styling
# --------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #172554;
    text-align: center;
}

.subtitle {
    font-size: 16px;
    color: #64748b;
    text-align: center;
    margin-bottom: 30px;
}

.result-card {
    padding: 22px;
    border-radius: 14px;
    text-align: center;
    margin-top: 20px;
}

.spam-card {
    background-color: #fee2e2;
    border: 1px solid #fca5a5;
    color: #991b1b;
}

.ham-card {
    background-color: #dcfce7;
    border: 1px solid #86efac;
    color: #166534;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# 3. Load trained model
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "spam_model.pkl"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    saved_data = load_model()

    model = saved_data["model"]
    tfidf = saved_data["tfidf"]

except FileNotFoundError:
    st.error("Trained model not found! Please train the model first.")
    st.stop()


# --------------------------------
# 4. Sidebar
# --------------------------------

with st.sidebar:

    st.title("📩 Spam Detection AI")

    st.write("Machine Learning Based Email & SMS Classifier")

    st.divider()

    st.subheader("About Project")

    st.write(
        "This application uses Natural Language Processing "
        "and Machine Learning to identify spam messages."
    )

    st.divider()

    st.subheader("Technology Used")

    st.write("🐍 Python")
    st.write("🧠 NLP")
    st.write("📊 TF-IDF")
    st.write("🤖 Naive Bayes")
    st.write("🌐 Streamlit")

    st.divider()

    st.caption("Email & SMS Spam Detection Project")


# --------------------------------
# 5. Main application interface
# --------------------------------

st.markdown(
    '<div class="main-title">📩 Email & SMS Spam Detector</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Protect yourself from unwanted and suspicious messages using AI'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------
# 6. Model information
# --------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Model", "Naive Bayes")

with col2:
    st.metric("Accuracy", "95.13%")

with col3:
    st.metric("Technique", "TF-IDF")


st.divider()


# --------------------------------
# 7. Message input
# --------------------------------

st.subheader("🔍 Check Your Message")

st.write(
    "Enter an email or SMS message below to check whether it is spam."
)

message = st.text_area(
    "Enter your message:",
    placeholder="Example: Congratulations! You have won a free prize...",
    height=160,
    key="second_manual_message_input"
)

# --------------------------------
# 8. Prediction button
# --------------------------------

if st.button(
    "🔎 Check Message",
    use_container_width=True,
    key="check_manual_message_button"
):

    if not message.strip():

        st.warning("Please enter a message first.")

    else:

        # Preprocess message
        cleaned_message = preprocess_text(message)

        if not cleaned_message.strip():

            st.warning(
                "The message contains no usable text after preprocessing. "
                "Please enter another message."
            )

        else:

            # Convert message into TF-IDF
            message_tfidf = tfidf.transform([cleaned_message])

            # Predict
            prediction = model.predict(message_tfidf)[0]

            # Calculate model-estimated spam score
            probabilities = model.predict_proba(message_tfidf)[0]

            spam_index = list(model.classes_).index("spam")

            spam_score = probabilities[spam_index]

            # Display spam score
            st.subheader("📊 Spam Detection Score")

            st.metric(
                label="Model-estimated Spam Score",
                value=f"{spam_score * 100:.2f}%"
            )

            st.progress(float(spam_score))

            

            st.divider()

            st.subheader("📊 Detection Result")

            if prediction == "spam":

                st.markdown("""
                <div class="result-card spam-card">
                    <h1>🚨 SPAM MESSAGE</h1>
                    <h3>This message is classified as spam.</h3>
                </div>
                """, unsafe_allow_html=True)

            else:

                st.markdown("""
                <div class="result-card ham-card">
                    <h1>✅ HAM MESSAGE</h1>
                    <h3>This message is classified as legitimate.</h3>
                </div>
                """, unsafe_allow_html=True)

            # Show cleaned message
            st.subheader("📝 Preprocessed Message")

            st.code(cleaned_message)

            st.caption(
                "Note: This is an automated prediction, not a guarantee "
                "that a message is safe."
            )

# ==========================================
# EMAIL AUTHENTICATION ANALYSIS
# ==========================================

st.markdown("---")

st.header("🛡️ Email Authentication Analyzer")

st.write(
    "Upload an original .eml file to inspect "
    "its SPF, DKIM and DMARC authentication results."
)

uploaded_email = st.file_uploader(
    "Upload Original Email",
    type=["eml"],
    key="email_auth_upload"
)

if uploaded_email is not None:

    if st.button(
        "🔍 Analyze Email Authentication",
        key="analyze_email_auth_button"
    ):

        try:
            email_bytes = uploaded_email.getvalue()

            report = analyze_email_bytes(email_bytes)

            # ==========================================
            # EMAIL BODY SPAM DETECTION
            # ==========================================
            email_body = extract_email_body(email_bytes)
            email_prediction = None
            spam_score = None

            st.subheader("🤖 Email Spam Detection")

            if not email_body:

                st.warning("No readable email body was found.")

            else:

                cleaned_email = preprocess_text(email_body)

                if not cleaned_email.strip():

                    st.warning("Email body contains no usable text.")

                else:

                    email_tfidf = tfidf.transform([cleaned_email])

                    email_prediction = model.predict(email_tfidf)[0]

                    probabilities = model.predict_proba(email_tfidf)[0]

                    classes = list(model.classes_)
                    if "spam" not in classes:
                        raise ValueError(
                            "The trained model does not contain a spam class."
                        )

                    spam_score = probabilities[classes.index("spam")]

                    st.metric(
                        "Model-estimated Spam Score",
                        f"{spam_score * 100:.2f}%"
                    )

                    st.progress(float(spam_score))

                    if email_prediction == "spam":

                        st.error("🚨 SPAM EMAIL DETECTED!")

                    else:

                        st.success("✅ EMAIL CLASSIFIED AS HAM")

                    with st.expander("View extracted email body"):
                        st.text(email_body)

                    with st.expander("View preprocessed email"):
                        st.code(cleaned_email)

            # ==========================================
            # EMAIL AUTHENTICATION RESULTS
            # ==========================================
            authentication = report["authentication"]
            authentication_passed = {
                method: result == "PASS" or (
                    method == "DKIM" and "PASS" in result.split(", ")
                )
                for method, result in authentication.items()
            }

            # ==========================================
            # COMBINED EMAIL SECURITY REPORT
            # ==========================================
            security_findings = []
            if email_prediction is None:
                security_findings.append(
                    "Machine Learning: Analysis could not be performed"
                )
            elif email_prediction == "spam":
                security_findings.append(
                    "Machine Learning: SPAM detected"
                )
            else:
                security_findings.append(
                    "Machine Learning: HAM detected"
                )

            for method, result in authentication.items():
                if authentication_passed[method]:
                    security_findings.append(
                        f"{method}: Authentication passed"
                    )
                else:
                    security_findings.append(
                        f"{method}: Authentication requires attention ({result})"
                    )

            # ==========================================
            # EMAIL INFORMATION AND AUTHENTICATION
            # ==========================================
            st.subheader("📧 Email Information")

            st.write("**Subject:**", report["subject"])
            st.write("**Sender:**", report["sender_name"])
            st.write("**Email Address:**", report["sender_email"])

            st.subheader("🔐 Authentication Results")

            if not report["auth_header_found"]:
                st.warning(
                    "Gmail Authentication-Results header "
                    "was not found. Results cannot be verified."
                )

            col1, col2, col3 = st.columns(3)

            for column, method in zip(
                [col1, col2, col3],
                ["SPF", "DKIM", "DMARC"]
            ):

                result = authentication[method]

                with column:
                    st.metric(method, result)

                    if authentication_passed[method]:
                        st.success("Passed")
                    elif result == "NOT FOUND":
                        st.warning("Not found")
                    else:
                        st.error("Check required")

            if report["dkim_domains"]:
                st.write("**DKIM Signing Domains:**")

                for domain in report["dkim_domains"]:
                    st.write(f"- {domain}")

            st.info(
                "These results are read from the Gmail "
                "Authentication-Results header. This application "
                "does not independently verify DNS records or "
                "cryptographic signatures."
            )
            st.markdown("---")

            st.header("📋 Combined Email Security Report")

            st.subheader("Security Findings")

            for finding in security_findings:
                st.write("•", finding)

            if email_prediction == "spam":
                st.error(
                    "🚨 SECURITY WARNING: This email was classified as SPAM."
                )
            elif email_prediction is None:
                st.warning(
                    "The email body could not be classified. "
                    "Review the authentication results above."
                )
            elif not all(authentication_passed.values()):
                st.warning(
                    "⚠️ This email was classified as HAM, "
                    "but some authentication checks need attention."
                )
            else:
                st.success(
                    "No spam classification or authentication failure "
                    "was detected. This does not guarantee safety."
                )

            # Generate downloadable report
            prediction_text = (
                email_prediction.upper()
                if email_prediction is not None
                else "NOT AVAILABLE"
            )
            spam_score_text = (
                f"{spam_score * 100:.2f}%"
                if spam_score is not None
                else "NOT AVAILABLE"
            )
            report_text = f"""
EMAIL SECURITY ANALYSIS REPORT

Subject: {report['subject']}
Sender: {report['sender_name']}
Email Address: {report['sender_email']}

MACHINE LEARNING ANALYSIS
Prediction: {prediction_text}
Spam Score: {spam_score_text}

EMAIL AUTHENTICATION
SPF: {report['authentication']['SPF']}
DKIM: {report['authentication']['DKIM']}
DMARC: {report['authentication']['DMARC']}

SECURITY FINDINGS
{chr(10).join(security_findings)}

Note: This report provides automated analysis and does not guarantee
that an email is safe or malicious. Authentication results are read
from the email headers and are not independently verified.
"""

            st.download_button(
                label="📥 Download Security Report",
                data=report_text,
                file_name="email_security_report.txt",
                mime="text/plain",
                key="download_security_report_button"
            )

        except Exception as error:
            st.error(
                f"Unable to analyze the email: {error}"
            )
