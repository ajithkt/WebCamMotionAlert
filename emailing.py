import smtplib
from email.message import EmailMessage
import imghdr


PASSWORD = "yddlksdhbrsyuvya"
FROM_EMAIL = "saarttech@gmail.com"
TO_EMAIL = "saarttech@gmail.com"

def send_email(image_with_object):
    email_message = EmailMessage()
    email_message["Subject"] = "Something detected.."
    email_message.set_content("Something is been detected on the Camera. Please check.")
    with open(image_with_object, "rb") as file:
        image_data = file.read()
    email_message.add_attachment(image_data, maintype="image", subtype=imghdr.what(None, image_data))

    email_server = smtplib.SMTP("smtp.gmail.com", 587)
    email_server.ehlo()
    email_server.starttls()
    email_server.login(FROM_EMAIL, PASSWORD)
    email_server.sendmail(FROM_EMAIL,TO_EMAIL,email_message.as_string())
    email_server.quit()

if __name__ == "__main__":
    send_email(image_with_object="images/10.png")


