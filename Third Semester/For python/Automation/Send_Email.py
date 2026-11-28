import  smtplib
from email.message import EmailMessage
import getpass
sender = input("Enter sender Gamil: ")
password = getpass.getpass("Enter GamilApp Password: ")
receiver = input("Enter the Receiver Email : ")
msg = EmailMessage()
msg["From"] = sender
msg["To"] = receiver
msg["Subject"] = "Python Class"
msg.set_content("Hello Student, Welcome to Python class.")
server = smtplib.SMTP("smtp.gmail.com",587)
server.starttls()
server.login(sender,password)
server.send_message(msg)
server.quit()
print("Email Sent Successfully")