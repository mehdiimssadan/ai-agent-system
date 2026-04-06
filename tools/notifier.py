import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email_report(report_content, receiver_email):
    sender_email = "ton_email@gmail.com"
    password = "ton_mot_de_passe_application" # Ce n'est pas ton mot de passe normal

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = "🔔 Nouveaux Appels d'Offres Détectés - Maroc"

    body = f"Bonjour,\n\nVoici les opportunités détectées aujourd'hui :\n\n{report_content}"
    message.attach(MIMEText(body, "plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message.as_string())