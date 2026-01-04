import twilio
# Download the helper library from https://www.twilio.com/docs/python/install
#Your new Phone Number is +16235526625
from twilio.rest import Client
import random # generate random number

import os
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token  = os.getenv("TWILIO_AUTH_TOKEN")
twilio_from = os.getenv("TWILIO_FROM_NUMBER")

client = Client(account_sid, auth_token)

def sendOtp(phno):
    otp = random.randint(1000,9999)
    print("Your OTP is - ",otp)
    print('+91'+str(phno))
                                  
    message = client.messages.create(
         body='Dear Smart Kart Customer, your OTP is : ' + str(otp)+'. Valid for 5 minutes',
         from_=twilio_from,
         to='+91'+str(phno))
    
    #print(message.sid)
    return otp

def sendThanks(phno):
    
    message = client.messages.create(
         body='Dear Smart Kart Customer, Thank You For Shopping With Us !.',
         from_=twilio_from,
         to='+91'+str(phno)
     )
    
    print('Sent Msg')


    
