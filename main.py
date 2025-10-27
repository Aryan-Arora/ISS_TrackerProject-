import requests
import datetime
import smtplib
MY_LAT=51.507351
MY_LONG=-0.127750



parameters={
    "lng":MY_LONG,
    "lat":MY_LAT,
    "formatted":0
}
time_now=datetime.datetime.now()
current_hour=time_now.hour


response=requests.get("https://api.sunrise-sunset.org/json",params=parameters)
response.raise_for_status()
data=response.json()
sunrise=int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset=int(data["results"]["sunset"].split("T")[1].split(":")[0])
# this is done to obtain the hour of sunrise and sunset in terms of the 24 hour clock


response_iss=requests.get("http://api.open-notify.org/iss-now.json")
iss_latitude=float(response_iss.json()["iss_position"]["latitude"])
iss_longitude=float(response_iss.json()["iss_position"]["longitude"])

x=False
if current_hour>sunset and current_hour<sunrise:
    if iss_latitude-MY_LAT<=5 and iss_longitude-MY_LONG<=5:
        x=True

if x==True:
    my_email = "ENTER YOUR MAIL ID"
    password = "ENTER YOUR APP PASSWORD"
    connection = smtplib.SMTP("smtp.gmail.com")
    connection.starttls()
    connection.login(user=my_email, password=password)
    connection.sendmail(from_addr=my_email, to_addrs=my_email, msg="The international Space Station is just above your place it's time to view it ")
    connection.close()


