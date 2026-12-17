# Problem Statement

Phishing emails are fraudulent messages designed to steal personal information, passwords, banking details, and other sensitive data. Many users find it difficult to identify phishing emails because they may look similar to genuine emails.

The aim of this project is to develop an AI-based Phishing Email Detector using Python, Streamlit, and the Groq API. The application analyzes email content and identifies whether an email is legitimate or phishing.

It also provides confidence scores, warning signs, and safety recommendations to help users understand potential email threats.

The main goal is to improve email security and create awareness about phishing attacks.
### Test Results

The application was evaluated using 104 emails.

| Metric | Result |
|---|---:|
| Total emails | 104 |
| True Positive (TP) | 52 |
| False Positive (FP) | 1 |
| True Negative (TN) | 51 |
| False Negative (FN) | 0 |
| Accuracy | 99.0% |
| Precision | 98.1% |
| Recall | 100.0% |

The application correctly classified 103 out of 104 emails.

### Result Summary

- Correct predictions: 102
- Incorrect predictions: 1
- The model achieved approximately 99% accuracy on the evaluation dataset.
- The results show that the model performed well on this dataset.

### Improvement and Re-testing

**Improvement:**

The initial version detected suspicious links but did not provide detailed URL validation. The application was improved by adding additional URL checks.

The improved system can now:
- Detect links that do not use HTTPS.
- Identify invalid or missing URL domains.
- Detect unusual internationalized domains.
- Identify URLs with many subdomains.
- Compare the link domain with the sender domain.

**Re-testing:**

A sample phishing email (E104) was tested after the improvement.

- Actual label: Phishing
- Predicted label: Phishing
- Detected warning: Suspicious or insecure link
- Additional warning: Link does not use HTTPS

The test was successful. The application correctly identified the phishing email and displayed the URL warning evidence.

**Final evaluation on 104 emails:**
- Accuracy: 99.0%
- Precision: 98.1%
- Recall: 100.0%

- Actual label: Phishing
- Predicted label: Phishing
- Detected warning: Suspicious or insecure link
- Additional warning: Link does not use HTTPS

The test was successful. The application correctly identified the phishing email and displayed the URL warning evidence.

**Final evaluation on 104 emails:**
- Accuracy: 99.0%
- Precision: 98.1%
- Recall: 100.0%
## Responsible AI Checks

1. **Privacy:** Avoid entering personal or sensitive information into the application.
2. **Transparency:** The application displays warning signs to explain why an email may be suspicious.
3. **Human Review:** Users should verify suspicious emails instead of depending completely on AI predictions.
4. **Accuracy:** The model may sometimes produce false positives or false negatives.
5. **Security:** The Groq API key should be stored securely using Streamlit Secrets and should not be uploaded to GitHub.

### Conclusion

Responsible AI practices help make the Phishing Email Detector safer, more transparent, and more reliable for users.
## Live Demo
## Technologies Used

- **Python** – Main programming language.
- **Streamlit** – Web application interface.
- **Pandas** – Reading and processing email datasets.
- **Regular Expressions (Regex)** – Detecting suspicious words and links.
- **URL Parsing** – Checking URL security and sender-domain mismatches.
- **JSON** – Displaying detected phishing warning signs.
- **CSV** – Storing email test data.

**Project:** Email Phishing Classifier

**Live Application:** https://my-ai-portfolio-8g6kcxmjgjaucefusg2xud.streamlit.app/

The application detects suspicious email warning signs, validates URLs, classifies emails as phishing or legitimate, and displays model evaluation metrics.
