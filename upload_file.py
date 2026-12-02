import shutil
from pathlib import Path
import os
import sys
import csv

UPLOAD_FOLDER = Path(__file__).resolve().parent


def upload():
    user_in = input("Enter the path to your CSV file: ").strip(" '\"\u202a\u202b")
    file_p = Path(user_in)

    print(f"Checking path: {file_p.resolve()}")

    if not file_p.exists():
        print("Error: File not found. Check the drive letter, spelling, or hidden extensions.")
        sys.exit(1)
    elif not file_p.is_file() or file_p.suffix.lower() != ".csv":
        print("Error: That path is a folder, not a file.")
        sys.exit(1)
    else:
        print("Success! Valid CSV file found.")


    p_dir = Path(__file__).resolve().parent
    destination_path = p_dir / file_p.name

    if file_p.resolve() != destination_path.resolve():
        shutil.copy2(file_p, destination_path)
        print(f"File successfully uploaded to: {destination_path}")

    return destination_path

def choose_file(dir,ext):
    match =[file for file in os.listdir(dir)
        if os.path.isfile(os.path.join(dir, file)) and file.lower().endswith(ext)
    ]

    if not match:
        print("No files available")
        sys.exit(1)

    if len(match) == 1:
        selected = match[0]
        print(f"Found one {ext} file: '{selected}' (auto-selected)")
        return os.path.join(dir, selected)
    else:
        print(f"\nAvailable {ext} files:")
        for index, filename in enumerate(match, start=1):
            print(f"  {index}. {filename}")

    while True:
        choice = input(f"Enter the number of the {ext} file to use (1-{len(match)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(match):
            selected = match[int(choice) - 1]
            return os.path.join(dir, selected)
        print("Invalid choice. Please enter a valid number from the list.")

def csv_file_email():
    email_list = []
    file_path = choose_file(UPLOAD_FOLDER, ".csv")
    confirm_input = input(f"\nReady to send emails using '{os.path.basename(file_path)}'? (y/n): ").strip().lower()
    if confirm_input != "y":
        print("Operation cancelled.")
        sys.exit(0)
        
    with open(file_path, "r", encoding="utf-8-sig") as csv_file:
        reader = csv.DictReader(csv_file)
        
        for row in reader:
            clean_row = {k.strip().lower(): v.strip() for k, v in row.items() if k}
            
            if "name" not in clean_row or "email" not in clean_row:
                print(f"Error: Expected 'name' and 'email' columns, but found: {list(row.keys())}")
                sys.exit(1)
                
            email_list.append({
                "name": clean_row["name"],
                "email": clean_row["email"]
            })

    return email_list
