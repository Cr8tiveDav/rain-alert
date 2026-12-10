import requests
import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

OWM_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
owm_api_key = os.environ.get("OWM_API_KEY")
account_sid = os.environ["TWILIO_ACCOUNT_SID"]
auth_token = os.environ["TWILIO_AUTH_TOKEN"]
client = Client(account_sid, auth_token)


parameters = {
    "lat": 6.5244,
    "lon": 3.3792,
    "appid": owm_api_key,
    "cnt": 4,
}

response = requests.get(OWM_Endpoint, params=parameters)
response.raise_for_status()
weather_data = response.json()

list_of_data = weather_data["list"]

weather_codes = [item["weather"][0]["id"] for item in list_of_data ]
print(weather_codes)

if any(code < 700 for code in weather_codes):
    message = client.messages.create(
        to="+2348088128836",
        from_="+17372508034",
        body="sms_order_confirmation",
    )
    print(message.sid)
