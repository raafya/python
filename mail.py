import smtplib
s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("rafiyaps7@gmail.com","mkmo spav mzan biuh")
msg="I Love You"
s.sendmail("rafiyaps7@gmail.com","ajmalcs40@gmail.com",msg)
s.quit()