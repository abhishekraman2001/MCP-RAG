from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

doc = SimpleDocTemplate("data/sample.pdf")

styles = getSampleStyleSheet()
story = []

text = """
Corporate Card Payment Policy

This document explains the internal payment processing rules
for corporate card operations.

Payment Rules:
1. All invoices must be approved before payment.
2. Payments above $10,000 require manager approval.
3. ACH payments are processed daily at 6 PM.
4. International wire transfers require compliance validation.
5. Failed transactions must be retried within 24 hours.

Fraud Detection:
1. Transactions above risk threshold are flagged.
2. Suspicious merchant activity is monitored.
3. High-risk countries require additional verification.

Support:
Contact finance-support@company.com for assistance.
"""

story.append(Paragraph(text, styles['BodyText']))
story.append(Spacer(1, 12))

doc.build(story)

print("PDF created successfully.")