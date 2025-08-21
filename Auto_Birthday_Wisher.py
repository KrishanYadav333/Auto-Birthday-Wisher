import pandas as pd
import datetime as dt
import smtplib
import os
from pathlib import Path
from getpass import getpass
from email.message import EmailMessage
from dotenv import load_dotenv

# --- Configuration ---
load_dotenv()  # Load environment variables from .env file

# Load credentials from environment variables, or prompt user if not found.
GMAIL_ID = os.getenv("GMAIL_ID")
GMAIL_PSWD = os.getenv("GMAIL_PSWD")
m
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


def main():
    """Main function to check for birthdays and send wishes."""
    global GMAIL_ID, GMAIL_PSWD
    if not GMAIL_ID:
        GMAIL_ID = input("Enter your Gmail address: ")
    if not GMAIL_PSWD:
        GMAIL_PSWD = getpass("Enter your Gmail password or App Password: ")

    try:
        df = pd.read_excel(DATA_FILE)
    except FileNotFoundError:
        print(f"Error: The data file was not found at '{DATA_FILE}'")
        print("Please ensure 'data.xlsx' is in the same directory as the script.")
        return

    today_str = dt.date.today().strftime("%d-%m")
    current_year = str(dt.date.today().year)
    indices_to_update = []

    for index, person in df.iterrows():
        try:
            # Assuming birthday is in 'DD-MM-YYYY' format in Excel.
            # pd.to_datetime is flexible, but dayfirst=True helps interpret DD-MM formats correctly.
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
                sender_email=GMAIL_ID,
                sender_password=GMAIL_PSWD
            )
            if success:
                indices_to_update.append(index)

    if indices_to_update:
        print(f"\nUpdating {len(indices_to_update)} record(s) in the data file...")
        for i in indices_to_update:
            old_years = df.loc[i, 'LastWishedYear']
            # Correctly handle appending the new year, especially for the first time.
            new_years = current_year if pd.isna(old_years) or str(old_years).strip() == '' else f"{old_years}, {current_year}"
            df.loc[i, 'LastWishedYear'] = new_years

        df.to_excel(DATA_FILE, index=False)
        print("Data file updated successfully.")
    else:
        print("\nNo new birthday wishes were sent today.")


if __name__ == "__main__":
    main()