"""
1-twilio client setup
2- user inputs
3- scheduling logic
4- send message


"""

from twilio.rest import Client
from datetime import datetime, timedelta
import time

account_sid=''
auth_token=''

client=Client(account_sid,auth_token)

def send_whatsapp_message(recipient_number,message_body):
    try:
        message=client.messages.create(
            from_= 'whatsapp:+',
            body=message_body,
            to=f'whatsapp:{recipient_number}'
        )

        print(f'Message sent successfully! Message SID{message.sid}')
    except Exception as e:
        print('An error has occured') 

name=input("Enter the recipient name :")
recipient_number=input("Enter the recipient whatsapp number with country code")
message_body=input("Enter the message")

date_str=input("Enter the date to send (YYYY-MM-DD)")
time_str=input("Enter time to send (HH:MM in 24 hr format)")

schedule_datetime=datetime.strptime(f'{date_str} {time_str}',"%Y-%m-%d %H:%M")
current_datetime=datetime.now()
time_diff=schedule_datetime-current_datetime

delay_seconds= time_diff.total_seconds()


if delay_seconds<=0:
    print("Specified time is in the past. ")

else:
    print(f'Message scheduled to be sent to {name} at {schedule_datetime}')

    time.sleep(delay_seconds)

    send_whatsapp_message(recipient_number,message_body)