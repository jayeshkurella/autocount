import smtplib
import ssl
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

try:
    from django.conf import settings
except ImportError:
    pass


class AutomatedEmail:
    """Class for Email"""

    def __init__(self, sent_from, sent_to):
        """ 
        sent_from: Name of the person who is sending email
        sent_to: Email of the person to whom email will be sent
        """
        self.message = MIMEMultipart("alternative")
        self.message["From"] = self.sent_from = sent_from
        self.sent_to = sent_to
        if isinstance(self.sent_to, (list, tuple)):
            self.message["To"] = ", ".join(self.sent_to)
        elif isinstance(self.sent_to, str):
            self.message["To"] = self.sent_to
        else:
            raise ValueError

        self.user_email = None
        self.password = None

        self.ssl_host = 'smtp.hostinger.com'
        self.ssl_port = 587
        self.is_ssl_set = False

    def add_subject(self, subject):
        """Add the subject to the email"""
        self.message["Subject"] = subject

    def set_login_details(self, user_email, password):
        """ Email will be send by using the following details """
        self.user_email = user_email
        self.password = password

    def set_smtp_ssl(self, ssl_host, ssl_port):
        self.ssl_host = ssl_host
        self.ssl_port = ssl_port
        self.is_ssl_set = True

    def add_alternative_text(self, text):
        """Add alternative text, just in case HTML doesn't gets rendered."""
        part1 = MIMEText(text, "plain")
        self.message.attach(part1)

    def add_html(self, html):
        """ Add HTML to the email"""
        part2 = MIMEText(html, "html")
        self.message.attach(part2)

    def send(self):
        """ Finally login and send the mail"""
        # Create a secure SSL context
        context = ssl.create_default_context()

        if not self.is_ssl_set:
            print(f"SSL is not set. Using Gmail's Host:'{self.ssl_host}' and Port:{self.ssl_port}")
        with smtplib.SMTP_SSL(self.ssl_host, self.ssl_port, context=context) as server:
            print(self.user_email, self.password)
            server.login(self.user_email, self.password)
            server.sendmail(self.user_email, [self.sent_to], self.message.as_string())
            print("email sent")

class HTMLPage:

    def __init__(self, html_path):
        self.html_path = html_path
        self.text = None

    def read_page(self):
        with open(self.html_path, 'r') as html:
            html_text = html.read()
        self.text = html_text

    def format_page(self, **kwargs):
        if self.text:
            self.text = self.text.format(**kwargs)
        else:
            raise Exception("Call read_page() first")

    def get_text(self):
        return self.text


def send_activation_email(user, user_email, activation_link):
    # Harcoded login details
    # user_email = "varsha.deshmukh@coderize.in"
    sent_from = "support@auto-counts.in"
    sent_from_password = "?XP#zM[z2ORO"
    sent_to = user_email

    email = AutomatedEmail(sent_from, sent_to)
    email.set_smtp_ssl(ssl_host="smtp.hostinger.com", ssl_port=465)
    email.add_subject("AutoCount Activation_link")
    email.set_login_details(user_email=sent_from, password=sent_from_password)

    link = activation_link
    text = f"""
    Hi , This is the alternative text if HTML Doesn't gets rendered.
    Here is your activation link
    {link}
    """
    html_path = os.path.join(settings.BASE_DIR, 'registration','templates', 'activation_email_template.html')
    html = HTMLPage(html_path)
    html.read_page()
    html.format_page(UserName=user, ActivationLink=link)

    email.add_alternative_text(text)
    email.add_html(html.get_text())

    email.send()


def send_forgot_password_link(username, link_with_passcode):
    # Harcoded login details

    sent_from = "support@auto-counts.in"
    sent_from_password =  "ql@o4_9uRiK"
    sent_to = username

    email = AutomatedEmail(sent_from, sent_to)
    email.set_smtp_ssl(ssl_host="smtp.hostinger.com", ssl_port=465)
    email.add_subject("AutoCount forgot_password_link")
    email.set_login_details(user_email=sent_from, password=sent_from_password)

    text = f"""
    Hi , This is the alternative text if HTML Doesn't gets rendered.
    Here is your activation link
    {link_with_passcode}
    """

    html_path = os.path.join(settings.BASE_DIR, 'registration','templates', 'password_reset_link_email.html')
    html = HTMLPage(html_path)
    html.read_page()
    html.format_page(UserName=username, ActivationLink=link_with_passcode)

    email.add_alternative_text(text)
    email.add_html(html.get_text())

    email.send()
    print(link_with_passcode)