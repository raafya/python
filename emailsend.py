import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
fromadd="rafiyaps7@gmail.com"
toadd="deepakvk6334@gmail.com"
msg=MIMEMultipart()
msg['From']=fromadd
msg['To']=toadd
msg['Subject']="This is an email"
body="Good morning"
msg.attach(MIMEText(body,'plain'))
filename='one.py'
attachment=open(filename,"rb")
p=MIMEBase("application",'octet-stream')
p.set_payload(attachment.read())
encoders.encode_base64(p)
p.add_header('Content-Disposition',"attachment;filename=%s"%filename)
msg.attach(p)
attachment.close()
s=smtplib.SMTP('smtp.gmail.com',587)
s.starttls()
s.login(fromadd,"mkmo spav mzan biuh")
text=msg.as_string()
s.sendmail(fromadd,toadd,text)
s.quit()