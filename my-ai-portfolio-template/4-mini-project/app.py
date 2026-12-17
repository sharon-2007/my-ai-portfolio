import html
import json
import math
import re
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
import streamlit as st


DATA_PATH = Path(__file__).with_name("emails.csv")
REQUIRED_COLUMNS = {"email_id", "sender", "subject", "body", "label"}
PHISHING_THRESHOLD = 3.0

RULES = [
    (
        "Credential or security-code request",
        re.compile(
            r"\b(?:password|passcode|credentials|PIN|one[- ]time (?:password|code)|OTP|verification code|"
            r"card details|card number|bank details|account number|banking credentials|work credentials)\b",
            re.IGNORECASE,
        ),
        3.0,
    ),
    (
        "Suspicious or insecure link",
        re.compile(r"https?://[^\s\"'<>]+", re.IGNORECASE),
        3.0,
    ),
    (
        "Threat or account consequence",
        re.compile(
            r"\b(?:account|mailbox|files|subscription|service|payment|parcel|wallet).{0,55}"
            r"(?:suspend(?:ed)?|clos(?:e|ed|ure)|disabl(?:e|ed)|cancel(?:led|ed)?|delet(?:e|ed)|"
            r"lock(?:ed)?|legal action|expire|held)\b|\b(?:permanent closure|account closure)\b",
            re.IGNORECASE,
        ),
        2.5,
    ),
    (
        "Urgent deadline or pressure",
        re.compile(
            r"\b(?:urgent(?:ly)?|immediately|within \d+ (?:minutes?|hours?)|"
            r"before \d+(?::\d+)?\s*(?:AM|PM)?|expires? today|today only|do not delay)\b",
            re.IGNORECASE,
        ),
        1.0,
    ),
    (
        "Unusual payment or fee request",
        re.compile(
            r"\b(?:pay (?:a |the )?(?:small )?(?:fee|charge)|processing fee|redelivery fee|"
            r"onboarding fee|transfer charge|send (?:the )?(?:payment|fee)|"
            r"enter your card number|gift cards?)\b",
            re.IGNORECASE,
        ),
        3.0,
    ),
    (
        "Unexpected prize or financial reward",
        re.compile(
            r"\b(?:you have won|you won|selected for .{0,25}(?:prize|cash|reward)|"
            r"lottery|unclaimed .{0,20}funds|claim .{0,25}(?:prize|reward|award))\b",
            re.IGNORECASE,
        ),
        3.0,
    ),
    (
        "Request to keep the request secret",
        re.compile(r"\b(?:keep (?:this|the request) secret|do not call me|confidential)\b", re.IGNORECASE),
        1.5,
    ),
    (
        "Sender domain may be impersonating a known brand",
        re.compile(
            r"(?:paypa[li1]|amaz[o0]n|micros[o0]ft|googl[e3i]|netfl[i1]x|office365|icloud|facebook)",
            re.IGNORECASE,
        ),
        2.5,
    ),
    (
        "Sender uses a reserved example domain",
        re.compile(r"\.example\b", re.IGNORECASE),
        2.0,
    ),
]


def check_suspicious_url(url, sender):
    """Check whether a URL has a suspicious structure or domain mismatch."""
    try:
        parsed = urlparse(url)
        domain = (parsed.hostname or "").lower().rstrip(".")
        sender_domain = (urlparse("//" + str(sender).split("@")[-1]).hostname or "").lower()

        warnings = []

        if parsed.scheme != "https":
            warnings.append("Link does not use HTTPS")

        if not domain:
            warnings.append("Invalid or missing URL domain")
        else:
            if domain.startswith("xn--") or ".xn--" in domain:
                warnings.append("URL contains an internationalized domain")

            if domain.count(".") >= 3:
                warnings.append("URL has many subdomains")

            if sender_domain and domain != sender_domain:
                warnings.append("Link domain differs from sender domain")

        return warnings

    except (ValueError, AttributeError):
        return ["Invalid URL"]

def check_suspicious_url(url, sender):
    try:
        parsed = urlparse(url)
        domain = (parsed.hostname or "").lower().rstrip(".")

        sender_domain = ""
        if "@" in str(sender):
            sender_domain = str(sender).split("@")[-1].lower().strip()

        warnings = []

        if parsed.scheme != "https":
            warnings.append("Link does not use HTTPS")

        if not domain:
            warnings.append("Invalid URL domain")
        else:
            if domain.startswith("xn--") or ".xn--" in domain:
                warnings.append("URL contains an internationalized domain")

            if domain.count(".") >= 3:
                warnings.append("URL has many subdomains")

            if sender_domain and domain != sender_domain:
                warnings.append("Link domain differs from sender domain")

        return warnings

    except (ValueError, AttributeError):
        return ["Invalid URL"]


def find_warning_signs(email):
    """Return matched rule evidence and the combined heuristic risk score."""

    searchable_fields = (
        ("sender", str(email["sender"])),
        ("subject", str(email["subject"])),
        ("body", str(email["body"])),
    )

    warning_signs = []
    risk_score = 0.0

    for sign, pattern, weight in RULES:
        for field, text in searchable_fields:
            match = pattern.search(text)
            if match:
                warning_signs.append({
                    "sign": sign,
                    "field": field,
                    "evidence": match.group(0)
                })
                risk_score += weight
                break

    # Additional URL validation
    urls = re.findall(
        r"https?://[^\s\"'<>]+",
        str(email["subject"]) + " " + str(email["body"]),
        re.IGNORECASE
    )

    for url in urls:
        url_warnings = check_suspicious_url(url, email["sender"])

        for warning in url_warnings:
            warning_signs.append({
                "sign": warning,
                "field": "body",
                "evidence": url
            })
            risk_score += 1.0

    return warning_signs, risk_score


def classify_email(email):
    warning_signs, risk_score = find_warning_signs(email)
    is_phishing = risk_score >= PHISHING_THRESHOLD
    margin = abs(risk_score - PHISHING_THRESHOLD)
    confidence = 0.5 + 0.45 * (1 - math.exp(-margin / 3))

    return {
        "prediction": "Phishing" if is_phishing else "Legitimate",
        "confidence": confidence,
        "warning_signs": warning_signs,
        "risk_score": risk_score,
    }


def calculate_metrics(df):
    actual_phishing = df["label"].eq("Phishing")
    predicted_phishing = df["prediction"].eq("Phishing")
    true_positive = int((actual_phishing & predicted_phishing).sum())
    false_positive = int((~actual_phishing & predicted_phishing).sum())
    false_negative = int((actual_phishing & ~predicted_phishing).sum())
    true_negative = int((~actual_phishing & ~predicted_phishing).sum())
    total = len(df)

    return {
        "accuracy": (true_positive + true_negative) / total if total else 0.0,
        "precision": (
            true_positive / (true_positive + false_positive)
            if true_positive + false_positive
            else 0.0
        ),
        "recall": (
            true_positive / (true_positive + false_negative)
            if true_positive + false_negative
            else 0.0
        ),
        "true_positive": true_positive,
        "false_positive": false_positive,
        "true_negative": true_negative,
        "false_negative": false_negative,
    }


def render_highlighted_body(body, warning_signs):
    matches = [
        sign["evidence"]
        for sign in warning_signs
        if sign["field"] == "body" and sign["evidence"]
    ]
    if not matches:
        return html.escape(body)

    pattern = re.compile(
        "(" + "|".join(re.escape(match) for match in sorted(set(matches), key=len, reverse=True)) + ")",
        re.IGNORECASE,
    )
    parts = []
    last_end = 0
    for match in pattern.finditer(body):
        parts.append(html.escape(body[last_end : match.start()]))
        parts.append(
            '<mark style="background-color:#ffe08a;color:#422006;padding:1px 3px;border-radius:3px;">'
            + html.escape(match.group(0))
            + "</mark>"
        )
        last_end = match.end()
    parts.append(html.escape(body[last_end:]))
    return "".join(parts)


st.set_page_config(page_title="Email Phishing Classifier", page_icon="✉️", layout="wide")
st.title("Email Phishing Classifier")
st.caption(
    "Review email warning signs, inspect the message, and compare the rule-based predictions "
    "with the labels in emails.csv."
)

try:
    emails = pd.read_csv(DATA_PATH)
except (OSError, pd.errors.ParserError, UnicodeDecodeError) as error:
    st.error(f"Could not load {DATA_PATH.name}: {error}")
    st.stop()

missing_columns = REQUIRED_COLUMNS - set(emails.columns)
if missing_columns:
    st.error("emails.csv is missing required columns: " + ", ".join(sorted(missing_columns)))
    st.stop()

emails["label"] = emails["label"].astype(str).str.strip()
if not emails["label"].isin(["Phishing", "Legitimate"]).all():
    st.error("The label column must contain only 'Phishing' or 'Legitimate'.")
    st.stop()
if emails.empty:
    st.error("emails.csv contains no email records.")
    st.stop()

results = emails.apply(classify_email, axis=1)
emails["prediction"] = results.map(lambda result: result["prediction"])
emails["confidence"] = results.map(lambda result: result["confidence"])
emails["warning_signs"] = results.map(lambda result: result["warning_signs"])
metrics = calculate_metrics(emails)

st.subheader("Model evaluation")
st.caption(
    "Metrics use the CSV's ground-truth label, with Phishing treated as the positive class. "
    "Confidence is a heuristic score, not a calibrated probability."
)
metric_columns = st.columns(3)
metric_columns[0].metric("Accuracy", f"{metrics['accuracy']:.1%}")
metric_columns[1].metric("Precision", f"{metrics['precision']:.1%}")
metric_columns[2].metric("Recall", f"{metrics['recall']:.1%}")
st.caption(
    f"TP: {metrics['true_positive']} · FP: {metrics['false_positive']} · "
    f"TN: {metrics['true_negative']} · FN: {metrics['false_negative']} · "
    f"{len(emails)} emails"
)

st.subheader("Email viewer")
email_ids = emails["email_id"].astype(str).tolist()
selected_id = st.selectbox("Choose an email", email_ids)
selected = emails.loc[emails["email_id"].astype(str).eq(selected_id)].iloc[0]
result = classify_email(selected)

left, right = st.columns([2, 1])
with left:
    st.markdown(f"**From:** {html.escape(str(selected['sender']))}")
    st.markdown(f"**Subject:** {html.escape(str(selected['subject']))}")
    st.markdown("**Message**")
    st.markdown(
        '<div style="border:1px solid #d1d5db;border-radius:8px;padding:14px;'
        'line-height:1.6;white-space:pre-wrap;">'
        + render_highlighted_body(str(selected["body"]), result["warning_signs"])
        + "</div>",
        unsafe_allow_html=True,
    )

with right:
    st.metric("Classification", result["prediction"])
    st.metric("Confidence", f"{result['confidence']:.1%}")
    st.caption(f"Ground-truth label: **{selected['label']}**")
    st.markdown("**Warning signs (JSON)**")
    st.json(result["warning_signs"])

    if result["prediction"] == "Phishing":
        tip = (
            "Do not use links or contact details in this message. Verify the request through "
            "the organisation's official app, saved bookmark, or a phone number you already trust. "
            "Never share passwords, PINs, or one-time codes."
        )
    elif result["warning_signs"]:
        tip = (
            "This message has some signals worth checking, but they are not enough on their own "
            "to classify it as phishing. Confirm the sender and any request using a separate, "
            "trusted channel before sharing information or taking action."
        )
    else:
        tip = (
            "No common phishing warning signs were detected. Still check that the sender address "
            "is genuine, and open services using a bookmark or official app rather than an unexpected link."
        )
    st.info("**What to check:** " + tip)

with st.expander("View all predictions"):
    st.dataframe(
        emails[["email_id", "sender", "subject", "label", "prediction", "confidence"]],
        use_container_width=True,
        hide_index=True,
    )
