# Problem Statement

Phishing emails are fraudulent messages designed to steal personal information, passwords, banking details, and other sensitive data. Many users find it difficult to identify phishing emails because they may look similar to genuine emails.

The aim of this project is to develop an AI-based Phishing Email Detector using Python, Streamlit, and the Groq API. The application analyzes email content and identifies whether an email is legitimate or phishing.

It also provides confidence scores, warning signs, and safety recommendations to help users understand potential email threats.

The main goal is to improve email security and create awareness about phishing attacks.
## Test Results

The Phishing Email Detector was evaluated using a dataset containing 103 emails.

### Evaluation Results

| Metric | Result |
|---|---:|
| Total emails tested | 103 |
| True Positive (TP) | 51 |
| False Positive (FP) | 1 |
| True Negative (TN) | 51 |
| False Negative (FN) | 0 |
| Accuracy | 99% |

### Result Summary

- Correct predictions: 102
- Incorrect predictions: 1
- The model achieved approximately 99% accuracy on the evaluation dataset.
- The results show that the model performed well on this dataset.

## Improvement and Re-testing

### Improvement

The project can be improved by adding better URL and domain checking to identify suspicious links in emails. This can help detect phishing emails more effectively.

### Re-testing

After adding the improvement, the application should be tested again using both genuine and phishing emails. The new results should be compared with the previous test results to check whether the detection has improved.
## Responsible AI Checks

1. **Privacy:** Avoid entering personal or sensitive information into the application.
2. **Transparency:** The application displays warning signs to explain why an email may be suspicious.
3. **Human Review:** Users should verify suspicious emails instead of depending completely on AI predictions.
4. **Accuracy:** The model may sometimes produce false positives or false negatives.
5. **Security:** The Groq API key should be stored securely using Streamlit Secrets and should not be uploaded to GitHub.

### Conclusion

Responsible AI practices help make the Phishing Email Detector safer, more transparent, and more reliable for users.
