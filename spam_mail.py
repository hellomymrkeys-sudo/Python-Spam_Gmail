import smtplib
toaddrs = 'akunshopeebarokah79@gmail.com'
fromaddrs = 'hellomymrkeys@gmail.com'
message = 'HI My name is MR.Keys'
with smtplib.SMTP('smtp.gmail.com', 587) as smtpserver:
    smtpserver.ehlo()
    smtpserver.starttls()
    smtpserver.ehlo()
    smtpserver.login('hellomymrkeys@gmail.com', 'lwbj gyzm epdn ipks')
    
    for i in range(2):
        smtpserver.sendmail(fromaddrs, toaddrs, message)
    
    print(i)
