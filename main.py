import os
import smtplib
import time
from datetime import datetime
import gspread
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from oauth2client.service_account import ServiceAccountCredentials

SAMPLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/17jhC_bGcdqe2DXbFjL0KPeNNWqqU3sClBeCbF5MsKPQ/edit?gid=0#gid=0"

ACCOUNTS_MAP = [
    {"email": "arslanjaved.seo0786@gmail.com", "tab": "arslanjaved.seo0786"},
    {"email": "sophiadaniel.co.uk@gmail.com", "tab": "sophiadaniel.co.uk"},
    {"email": "ninagould.co.uk@gmail.com", "tab": "ninagould.co.uk"},
    {"email": "myfirstfirm.ceo@gmail.com", "tab": "myfirstfirm.ceo"},
    {"email": "sofiiakalmuk.seo786@gmail.com", "tab": "sofiiakalmuk.seo786"},
    {"email": "eisha.seoexpert.us@gmail.com", "tab": "eisha.seoexpert.us"},
    {"email": "alesiapop.au@gmail.com", "tab": "alesiapop.au"},
    {"email": "contact.hackmd@gmail.com", "tab": "contact.hackmd"},
]

def get_client():
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name("google_creds.json", scope)
    return gspread.authorize(creds)

def get_passwords(accounts_sheet):
    records = accounts_sheet.get_all_records()
    pass_dict = {}
    for r in records:
        acc_email = str(r.get("Account_Email", "")).strip()
        app_pass = str(r.get("App_Password", "")).strip()
        if acc_email:
            pass_dict[acc_email] = app_pass
    return pass_dict

def build_proposal(website, niche):
    subject = f"Quick question regarding editorial content & placement on {website}"
    body = f"""Hi Team,

I was reviewing {website} and really liked your content focus around {niche}.

We provide guest posting, editorial link insertions, and content writing services across genuine websites with verified organic traffic and clean link profiles (no PBNs).

You can take a look at a sample selection from our inventory here:
{SAMPLE_SHEET_URL}

We currently manage an active network of over 10,000+ verified partner websites across various niches. If you don't find a direct fit in the sample link above, please share your specific criteria (target DA/DR, minimum monthly traffic, or specific niche), and I will send over a custom-matched inventory list.

Would you be open to exploring a placement or content collaboration?

Best regards,
Outreach Team
"""
    return subject, body

def send_email(to_email, website, niche, sender_email, app_password):
    subject, body = build_proposal(website, niche)
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, app_password)
    server.send_message(msg)
    server.quit()

def run_outreach():
    client = get_client()
    spreadsheet = client.open("Guest Posting Outreach Master Sheet")
    accounts_sheet = spreadsheet.worksheet("Sender_Accounts")
    passwords = get_passwords(accounts_sheet)

    for acc in ACCOUNTS_MAP:
        sender_email = acc["email"]
        tab_name = acc["tab"]
        app_pass = passwords.get(sender_email, "")

        if not app_pass or app_pass == "YOUR_APP_PASSWORD":
            print(f"Skipping {sender_email}: App_Password not set in Sender_Accounts.")
            continue

        ws = spreadsheet.worksheet(tab_name)
        rows = ws.get_all_records()
        sent_count = 0
        daily_limit = 40

        for idx, row in enumerate(rows, start=2):
            if sent_count >= daily_limit:
                break

            status = str(row.get("Status", "")).strip().lower()
            to_email = str(row.get("Email", "")).strip()
            website = str(row.get("Website", "")).strip() or (to_email.split("@")[-1] if "@" in to_email else "")
            niche = str(row.get("Niche", "")).strip() or "Tech & Business"

            if to_email and status != "sent":
                try:
                    send_email(to_email, website, niche, sender_email, app_pass)
                    sent_count += 1
                    ws.update_cell(idx, 4, "Sent")
                    ws.update_cell(idx, 5, datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"))
                    print(f"[{tab_name}] Sent ({sent_count}/{daily_limit}) -> {to_email}")
                    time.sleep(45)
                except Exception as e:
                    print(f"[{tab_name}] Error sending to {to_email}: {e}")

if __name__ == "__main__":
    run_outreach()
