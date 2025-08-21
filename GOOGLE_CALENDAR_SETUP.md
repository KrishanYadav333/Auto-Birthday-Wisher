# Google Calendar Integration Setup

## Step 1: Enable Google Calendar API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the **Google Calendar API**:
   - Go to "APIs & Services" > "Library"
   - Search for "Google Calendar API"
   - Click "Enable"

## Step 2: Create Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. Choose "Desktop application"
4. Name it "Birthday Wisher"
5. Download the JSON file
6. Rename it to `credentials.json`
7. Place it in your app folder

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Run the App

```bash
python Auto_Birthday_Wisher.py
```

The first time you run it, it will:
1. Open a browser for Google authentication
2. Ask for calendar access permission
3. Save the token for future use

## How It Works

The app will:
- Check your Google Calendar for events containing "birthday" or "bday"
- Extract names from birthday events
- Send personalized birthday emails
- Also check your Excel file for additional contacts

## Adding Email Addresses

For Google Calendar contacts, you can:
1. Add email addresses in the event description
2. Or maintain them in the Excel file with matching names

**Note**: The app currently prints calendar birthdays. To send emails, you need to provide email addresses for those contacts.