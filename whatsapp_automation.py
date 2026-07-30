



import os
import pandas as pd
from datetime import datetime, timedelta
import pywhatkit

print("""
           ╔══════════════════════════════════╗
           ║     WHATSAPP AUTOMATION TOOL     ║
           ╚══════════════════════════════════╝

**********************************************************

        Send Message                    Enter  →  1
        Send to CSV Contacts            Enter  →  2
        View History                    Enter  →  3
        Clear History                   Enter  →  4
        Exit                            Enter  →  5

***********************************************************
""")


def get_valid_int(prompt, min_val=None, max_val=None):
    """Safely takes integer input with optional range check."""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"❌ Value must be at least {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"❌ Value must be at most {max_val}.")
                continue
            return value
        except ValueError:
            print("❌ Invalid input! Enter a number.")


def is_valid_phone(phone):
    """Checks phone number has country code and is all digits after +."""
    return phone.startswith("+") and phone[1:].isdigit() and len(phone) >= 10


def add_minutes(hour, minute, add):
    """Adds minutes to a given time, rolling over hours correctly."""
    total = hour * 60 + minute + add
    return (total // 60) % 24, total % 60


def get_safe_start_time(hour, minute, min_buffer_seconds=90):
    """
    pywhatkit only schedules for today (hour:minute, no date).
    If the requested time has already passed or is too close to
    now, push it forward by 2 minutes so WhatsApp Web has time to load.
    """
    now = datetime.now()
    scheduled = now.replace(hour=hour, minute=minute, second=0, microsecond=0)

    if scheduled <= now + timedelta(seconds=min_buffer_seconds):
        print("⚠️  Scheduled time is too close to now — pushing ahead for safety.")
        scheduled = now + timedelta(minutes=2)

    return scheduled.hour, scheduled.minute


def log_history(phone, message):
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(f"Date: {datetime.now()} | To: {phone} | Message: {message}\n")


while True:
    option = input("\nChoose: ")

    if option == "1":
        count = get_valid_int("How many contacts? : ", min_val=1)
        contacts = []

        for i in range(count):
            phone = input(f"Enter Phone Number {i+1} (with country code, e.g. +91...): ")
            if not is_valid_phone(phone):
                print("❌ Invalid phone number! Must start with + and contain only digits.")
                continue
            message = input("Enter Message: ")
            contacts.append((phone, message))

        if not contacts:
            print("❌ No valid contacts entered.")
            continue

        hour = get_valid_int("Send at Hour (0-23): ", min_val=0, max_val=23)
        minute = get_valid_int("Send at Minute (0-59): ", min_val=0, max_val=59)
        hour, minute = get_safe_start_time(hour, minute)

        confirm = input(f"Send {len(contacts)} message(s)? (yes/no): ")

        if confirm.strip().lower() == "yes":
            for i, (phone, message) in enumerate(contacts):
                send_hour, send_minute = add_minutes(hour, minute, i * 2)
                try:
                    pywhatkit.sendwhatmsg(phone, message, send_hour, send_minute, wait_time=15)
                    print(f"✅ Message {i+1} Scheduled for {send_hour:02d}:{send_minute:02d}!")
                    log_history(phone, message)
                except Exception as e:
                    print(f"❌ Error sending to {phone}: {e}")
        else:
            print("❌ Message Cancelled!")

    elif option == "2":
        if not os.path.exists("contacts.csv"):
            print("❌ contacts.csv not found!")
            continue

        df = pd.read_csv("contacts.csv", dtype={"Number": str})

        if "Number" not in df.columns or "Name" not in df.columns:
            print("❌ contacts.csv must have 'Name' and 'Number' columns!")
            continue

        if df.empty:
            print("❌ contacts.csv has no contacts!")
            continue

        message = input("Enter Message: ")
        hour = get_valid_int("Send at Hour (0-23): ", min_val=0, max_val=23)
        minute = get_valid_int("Send at Minute (0-59): ", min_val=0, max_val=59)
        hour, minute = get_safe_start_time(hour, minute)

        confirm = input(f"Send to {len(df)} contact(s)? (yes/no): ")

        if confirm.strip().lower() == "yes":
            for i, row in df.iterrows():
                phone = str(row["Number"]).strip()
                if not is_valid_phone(phone):
                    print(f"❌ Skipped {row['Name']}: invalid number format ({phone})")
                    continue
                send_hour, send_minute = add_minutes(hour, minute, i * 2)
                try:
                    pywhatkit.sendwhatmsg(phone, message, send_hour, send_minute, wait_time=15)
                    print(f"✅ Message scheduled for {row['Name']} at {send_hour:02d}:{send_minute:02d}!")
                    log_history(phone, message)
                except Exception as e:
                    print(f"❌ Error sending to {row['Name']}: {e}")
        else:
            print("❌ Cancelled!")

    elif option == "3":
        if os.path.exists("history.txt"):
            with open("history.txt", "r", encoding="utf-8") as f:
                print(f.read())
        else:
            print("❌ No history found!")

    elif option == "4":
        if os.path.exists("history.txt"):
            os.remove("history.txt")
            print("✅ History cleared!")
        else:
            print("❌ No history found!")

    elif option == "5":
        print("👋 Bye!")
        break

    else:
        print("❌ Invalid Option! Choose between 1-5.")










