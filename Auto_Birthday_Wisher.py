import pandas as pd
from datetime import date
import smtplib
import os
from pathlib import Path
from getpass import getpass
from email.message import EmailMessage
from dotenv import load_dotenv

# --- Configuration ---
load_dotenv()  # Load environment variables from .env file

# Path to the data file, located in the same directory as the script
SCRIPT_DIR = Path(__file__).resolve().parent
DATA_FILE = SCRIPT_DIR / "data.xlsx"


def send_birthday_email(recipient_email, subject, message, sender_email, sender_password):
    """
    Sends an email using Gmail's SMTP server.

    Args:
        recipient_email (str): The recipient's email address.
        subject (str): The subject of the email.
        message (str): The body of the email.
        sender_email (str): The sender's Gmail address.
        sender_password (str): The sender's Gmail password or App Password.

    Returns:
        bool: True if the email was sent successfully, False otherwise.
    """
    msg = EmailMessage()
    msg.set_content(message)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = recipient_email

    try:
        # Use a 'with' statement for automatic connection management
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()  # Secure the connection
            server.login(sender_email, sender_password)
            server.send_message(msg)
            print(f"Successfully sent birthday wish to {recipient_email}.")
            return True
    except smtplib.SMTPAuthenticationError:
        print("\nAuthentication failed. Please check your email/password.")
        print("Note: It's highly recommended to use a Google App Password for security.")
        return False
    except Exception as e:
        print(f"An error occurred while sending email to {recipient_email}: {e}")
        return False


def get_credentials():
    """Get email credentials from environment or user input."""
    gmail_id = os.getenv("GMAIL_ID")
    gmail_pswd = os.getenv("GMAIL_PSWD")
    
    if not gmail_id or gmail_id == "your_email@gmail.com":
        gmail_id = input("Enter your Gmail address: ")
    if not gmail_pswd or gmail_pswd == "your_app_password":
        gmail_pswd = getpass("Enter your Gmail App Password: ")
    
    return gmail_id, gmail_pswd


def main():
    """Main function to check for birthdays and send wishes."""
    gmail_id, gmail_pswd = get_credentials()

    try:
        df = pd.read_excel(DATA_FILE)
    except FileNotFoundError:
        print(f"Error: The data file was not found at '{DATA_FILE}'")
        print("Please ensure 'data.xlsx' is in the same directory as the script.")
        return

    today_str = date.today().strftime("%d-%m")
    current_year = str(date.today().year)
    indices_to_update = []

    for index, person in df.iterrows():
        try:
            birthday_date = pd.to_datetime(person['Birthday'], dayfirst=True).date()
            birthday_str = birthday_date.strftime("%d-%m")
        except (ValueError, TypeError):
            print(f"Warning: Could not parse birthday for '{person.get('Name', 'N/A')}' at row {index + 2}. Skipping.")
            continue

        last_wished_years = str(person.get('LastWishedYear', ''))
        if birthday_str == today_str and current_year not in last_wished_years:
            print(f"\nFound a birthday today: {person['Name']}. Preparing to send a wish...")
            success = send_birthday_email(
                recipient_email=person['Email'],
                subject="Happy Birthday!",
                message=person['Dialogue'],
                sender_email=gmail_id,
                sender_password=gmail_pswd
            )
            if success:
                indices_to_update.append(index)

    if indices_to_update:
        print(f"\nUpdating {len(indices_to_update)} record(s) in the data file...")
        for i in indices_to_update:
            old_years = df.loc[i, 'LastWishedYear']
            new_years = current_year if pd.isna(old_years) or str(old_years).strip() == '' else f"{old_years}, {current_year}"
            df.loc[i, 'LastWishedYear'] = new_years

        df.to_excel(DATA_FILE, index=False)
        print("Data file updated successfully.")
    else:
        print("\nNo new birthday wishes were sent today.")


if __name__ == "__main__":
    main()