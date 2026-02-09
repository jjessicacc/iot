import smtplib
smtpobj = smtplib.SMTP('smtp.gmail.com', 587)
smtpobj.ehlo()
smtpobj.starttls()
smtpobj.ehlo()
smtpobj.login('24jn0228@jec.ac.jp', 'icdp uqep pliw cadk')

from email.mime.text import MIMEText
from email.utils import formatdate
msg = MIMEText('〇〇さん、おはようございます。')
msg['Subject'] = 'ラズパイからのメッセージ'
msg['From'] = '24jn0228@jec.ac.jp'
msg['To'] = '24jn0228@jec.ac.jp'
msg['Date'] = formatdate()
print(msg)

smtpobj.sendmail('24jn0228@jec.ac.jp', '24jn0228@jec.ac.jp', msg.as_string())
smtpobj.close()
