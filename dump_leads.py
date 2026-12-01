import re
import gspread
from oauth2client.service_account import ServiceAccountCredentials

RAW_EMAILS_TEXT = """
# Yahan apni email list paste karein
"""

ACCOUNTS = [
    "arslanjaved.seo0786",
    "sophiadaniel.co.uk",
    "ninagould.co.uk",
    "myfirstfirm.ceo",
    "sofiiakalmuk.seo786",
    "eisha.seoexpert.us",
    "alesiapop.au",
    "contact.hackmd"
]

def dump_leads_to_google_sheet():
    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', RAW_EMAILS_TEXT)
    unique_emails = list(dict.fromkeys(emails))
    print(f"Total Unique Leads Extracted: {len(unique_emails)}")

    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name("google_creds.json", scope)
    client = gspread.authorize(creds)
    
    spreadsheet = client.open("Guest Posting Outreach Master Sheet")

    account_data = {acc: [] for acc in ACCOUNTS}
    for idx, email in enumerate(unique_emails):
        domain = email.split('@')[-1]
        target_account = ACCOUNTS[idx % 8]
        account_data[target_account].append([email, domain, "Tech & Business / Software Development", "Pending", ""])

    for acc in ACCOUNTS:
        sheet = spreadsheet.worksheet(acc)
        rows_to_insert = account_data[acc]
        
        sheet.resize(rows=1) 
        sheet.resize(rows=len(rows_to_insert) + 1)
        
        sheet.append_rows(rows_to_insert, value_input_option='USER_ENTERED')
        print(f"Successfully uploaded {len(rows_to_insert)} leads to tab: {acc}")

if __name__ == "__main__":
    dump_leads_to_google_sheet()
