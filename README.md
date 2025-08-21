# Krishan's Auto Birthday Wisher

Personal automated birthday wisher by Krishan Yadav that sends personalized birthday emails to friends and family.

## Features

- Automatic birthday detection
- Personalized email messages
- Tracks sent wishes to avoid duplicates
- Secure credential handling

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Gmail** in `.env`:
   ```
   GMAIL_ID="gazzbro1191@gmail.com"
   GMAIL_PSWD="your_app_password"
   ```

3. **Google Calendar Integration** (Optional):
   - Follow `GOOGLE_CALENDAR_SETUP.md` for API setup
   - Download `credentials.json` from Google Cloud Console
   - App will auto-detect birthdays from your calendar

4. **Add contacts** to `data.xlsx`:
   - Name, Birthday (DD-MM-YYYY), Email, Message

5. **Run**:
   ```bash
   python Auto_Birthday_Wisher.py
   ```

---
**Created by Krishan Yadav**