from email.message import EmailMessage
import smtplib
from string import Template
from pathlib import Path
my_email = EmailMessage()
# html_template = Template(Path('templates/index.html').read_text())
# html_content = html_template.substitute({'name': 'igor', 'date': 'tomorrow'})

my_email['from'] = 'Igor <gtherth@gmail.com>'
my_email['to'] = 'gamemode2@gmail.com'
my_email['subject'] = 'Send messages again neefefefefefefff html'
my_email.set_content("This is text to send")


# with open('images/picture.jpg', 'rb') as img:
# img_date = img.read()
# my_email.add_attachment(img_date, maintype='image',
# subtype='jpg', filename='picture.jpg')

with smtplib.SMTP(host='localhost', port=2525) as smtp_server:
    smtp_server.ehlo()
    # smtp_server.starttls()
    # smtp_server.login('username', 'password')
    smtp_server.send_message(my_email)
    print('Done')
