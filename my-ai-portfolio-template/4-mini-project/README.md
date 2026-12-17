# Email Phishing Classifier

## Problem Statement

Phishing emails are fraudulent messages designed to steal personal information, passwords, banking details, and other sensitive data.

The aim of this project is to develop an Email Phishing Classifier using Python and Streamlit. The application analyzes email content, identifies suspicious warning signs, and classifies emails as Phishing or Legitimate.

## Technologies Used

- Python
- Streamlit
- Pandas
- Regular Expressions (Regex)
- URL Parsing
- JSON
- CSV

## Test Results

The application was evaluated using 104 emails.

| Metric | Result |
|---|---:|
| Total emails | 104 |
| True Positive | 52 |
| False Positive | 1 |
| True Negative | 51 |
| False Negative | 0 |
| Accuracy | 99.0% |
| Precision | 98.1% |
| Recall | 100.0% |

The application correctly classified 103 out of 104 emails.

## Improvement and Re-testing

### Improvement

The initial version detected suspicious links but did not provide detailed URL validation.

The application was improved to:
- Detect links that do not use HTTPS.
- Identify invalid or missing URL domains.
- Detect internationalized domains.
- Identify URLs with many subdomains.
- Compare link domains with sender domains.

### Re-testing

A sample phishing email (E104) was tested after the improvement.

- Actual label: Phishing
- Predicted label: Phishing
- Warning: Suspicious or insecure link
- Additional warning: Link does not use HTTPS

The test was successful.

## Responsible AI Checks

1. **Privacy:** Avoid entering personal or sensitive information.
2. **Transparency:** Display warning signs to explain suspicious emails.
3. **Human Review:** Users should verify suspicious emails independently.
4. **Accuracy:** The application may produce false positives or false negatives.
5. **Security:** Never upload API keys or passwords to GitHub.

## Conclusion

The Email Phishing Classifier helps users identify suspicious emails through rule-based detection and URL validation. It provides warning signs and evaluation metrics to improve awareness of phishing threats.

## Live Demo

[Open Email Phishing Classifier](https://my-ai-portfolio-8g6kcxmjgjaucefusg2xud.streamlit.app/)
