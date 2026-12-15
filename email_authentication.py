
import re
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr


def analyze_email_bytes(email_bytes):

    # Parse the uploaded original email
    email_message = BytesParser(
        policy=policy.default
    ).parsebytes(email_bytes)

    sender = email_message.get("From", "Not available")
    subject = email_message.get("Subject", "Not available")

    sender_name, sender_address = parseaddr(sender)

    # Read authentication results
    auth_headers = email_message.get_all(
        "Authentication-Results", []
    )

    # Prefer the result added by Gmail
    trusted_headers = [
        str(header)
        for header in auth_headers
        if str(header).lower().startswith("mx.google.com;")
    ]

    results = {
        "SPF": "NOT FOUND",
        "DKIM": "NOT FOUND",
        "DMARC": "NOT FOUND"
    }

    if trusted_headers:
        auth_text = " ".join(trusted_headers)

        for method in results:
            matches = re.findall(
                rf"\b{method.lower()}=(pass|fail|softfail|neutral|none|temperror|permerror)",
                auth_text,
                re.IGNORECASE
            )

            if matches:
                # Keep all DKIM results if there are multiple signatures
                if method == "DKIM":
                    results[method] = ", ".join(
                        value.upper() for value in matches
                    )
                else:
                    results[method] = matches[0].upper()

    # Extract DKIM signing domains
    dkim_domains = []

    for signature in email_message.get_all(
        "DKIM-Signature", []
    ):
        match = re.search(
            r"(?:^|;)\s*d=([^;\s]+)",
            str(signature),
            re.IGNORECASE
        )

        if match:
            dkim_domains.append(match.group(1))

    return {
        "subject": subject,
        "sender_name": sender_name,
        "sender_email": sender_address,
        "authentication": results,
        "dkim_domains": dkim_domains,
        "auth_header_found": bool(trusted_headers)
    }
