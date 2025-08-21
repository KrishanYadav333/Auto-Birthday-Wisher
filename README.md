# Auto Birthday Wisher

An automated birthday wisher that sends personalized birthday emails to your friends and family. The application uses an Excel file to store contact information and automatically sends wishes on their special day.

## Features

- Automatic birthday detection based on current date
- Personalized email messages for each contact
- Tracks sent wishes to avoid duplicates
- Secure credential handling with environment variables
- Clean and maintainable code structure

## Requirements

Install the required Python packages:

```bash
pip install pandas openpyxl python-dotenv
```

## Setup Instructions

### 1. Gmail App Password Setup
**Important**: Use Gmail App Passwords instead of your regular password for better security.

1. Enable 2-Factor Authentication on your Gmail account
2. Generate an App Password:
   - Go to Google Account settings
   - Security → 2-Step Verification → App passwords
   - Generate a new app password for "Mail"
   - Copy the 16-character password

### 2. Configuration

1. **Environment Variables**: Edit the `.env` file:
   ```
   GMAIL_ID="your_email@gmail.com"
   GMAIL_PSWD="your_16_character_app_password"
   ```

2. **Contact Data**: Update `data.xlsx` with your contacts:
   - **Name**: Contact's name
   - **Birthday**: Format as DD-MM-YYYY (e.g., "25-12-1990")
   - **Email**: Contact's email address
   - **Dialogue**: Personalized birthday message
   - **LastWishedYear**: Leave empty (automatically managed)

### 3. Running the Application

```bash
python Auto_Birthday_Wisher.py
```

## Security Notes

- Never commit your `.env` file with real credentials
- Use Gmail App Passwords instead of regular passwords
- The application will prompt for credentials if not found in environment variables

## File Structure

- `Auto_Birthday_Wisher.py` - Main application
- `data.xlsx` - Contact database
- `.env` - Environment variables (credentials)
- `README.md` - This documentation