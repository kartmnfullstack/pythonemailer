from email.message import EmailMessage
from smtplib import SMTP_SSL
from template_email import template, logo_image, banner_image
from upload_file import csv_file_email
import time
#from schedule_email import schedule

def send(email_id, email_password, email_subject):
    logo_bytes = logo_image()
    banner_bytes = banner_image()
    html_raw = template()
    recipients = csv_file_email()

    with SMTP_SSL("smtp.gmail.com", 465) as smtp:
        #if schedule:
        smtp.login(email_id, email_password)
        
        for person in recipients:
            name = person["name"]
            receiver_email = person["email"]
            
            email_object = EmailMessage()
            email_object["From"] = email_id
            email_object["To"] = receiver_email
            email_object["Subject"] = email_subject
            
            email_object.set_content(f"Hello {name}, your order #9482 has shipped.")
            email_object.add_alternative(html_raw.format(name=name), subtype="html")
            
            email_object.get_payload()[1].add_related(logo_bytes, maintype="image", subtype="jpg", cid="<logo>")
            email_object.get_payload()[1].add_related(banner_bytes, maintype="image", subtype="jpg", cid="<pic>")
            
            try:
                smtp.send_message(email_object)
                print(f"Sent to {name} ({receiver_email})")
            except Exception as e:
                print(f"Failed to send to {receiver_email}: {e}")
                
            time.sleep(2)
