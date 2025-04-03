import requests
import os
from dotenv import load_dotenv

load_dotenv()


API_KEY = os.getenv("API_KEY")
BALANCE_CHECK = os.getenv("BALANCE_CHECK")

sender = "DevIgnite"
message = """
Dear Team,

This is a reminder to that we have a meeting on Saturday 8:00pm
I'll be expecting all to give an update on their tasks.

Yours Team Lead,
Aaron Otu
"""

#numbers = ["0550716088","0242375859","0554683317","0508206402","0591470085"]
numbers = ["0201695572"]


def send_sms():
    try:
        for num in numbers:
            url =f'https://sms.arkesel.com/sms/api?action=send-sms&api_key={API_KEY}&to={num}&from={sender}&sms={message}'
            response = requests.get(url) 
            balance_response = requests.get(BALANCE_CHECK)

            if response.status_code == 200:
                print(f'Message send successfully to {num}')
                print("SMS Response",response.json())
                print("Balance Response:", balance_response.json())
            else:
                print(f'Failed to send message to {num}')
                print("SMS Response",response.text)
    except Exception as e:
        print(f'Error {e}')


send_sms()