import pandas as pd
import smtplib
import ssl
from email.message import EmailMessage

# -------- YOUR EMAIL DETAILS --------
sender_email = "bharathkumarj037@gmail.com"
app_password = "bsjm llzz mjvw rlbq"

# -------- LOAD EXCEL FILE --------
file_path = "students.xlsx"
data = pd.read_excel(file_path)

# -------- EMAIL CONTENT --------
subject = "OD Approval Notification"
body = """
Dear Student,

Your OD request has been approved.

Regards,
College Administration
"""

context = ssl.create_default_context()

# -------- SMTP CONNECTION --------
with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
    server.login(sender_email, app_password)

    for index, row in data.iterrows():

        receiver_email = row["Email"]

        msg = EmailMessage()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.set_content(body)

        server.send_message(msg)

print("Emails sent successfully!")