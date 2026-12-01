# Automated Guest Posting Outreach System

Yeh project 8 Gmail accounts ke zariye automated email outreach deliver karta hai.

## Files Description:
1. `main.py`: Outreach sending engine jo Google Sheet se 8 tabs se data utha kar daily emails bhejta hai.
2. `dump_leads.py`: Local helper script jo 724 unique emails ko 8 subsheets me 1-click par divide karke dump karti hai.
3. `requirements.txt`: Project dependencies list.
4. `.github/workflows/outreach.yml`: GitHub Actions cloud deployment configuration file.

## Setup Instructions:
1. Apni `google_creds.json` file ko main directory me rakhein.
2. Dependencies install karein:
   ```bash
   pip install -r requirements.txt
   ```
3. Script run karein:
   ```bash
   python main.py
   ```
