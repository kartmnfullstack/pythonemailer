import json
from send_email import send
from insert_csv import insert
from upload_file import upload

with open("credentials.json", "r", encoding="utf-8") as cred_file:
        auth_data = json.load(cred_file)
          
email_id = auth_data["email"]
email_password = auth_data["password"]
email_subject = "email"

if __name__ == "__main__":
    uploaded_csv = upload()
    insert(uploaded_csv)
    send(email_id,email_password,email_subject)