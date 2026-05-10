import requests,datetime,os
from dotenv import load_dotenv
load_dotenv()

APP_ID = os.getenv("APP_ID")
NUTRITION_API_KEY = os.getenv("NUTRITION_API_KEY")

GENDER = "male"
WEIGHT_KG = 65
HEIGHT_CM = 173
AGE = 20

nutrition_api_header = {
    "Content-Type":"application/json",
    "x-app-id":APP_ID,
    "x-app-key":NUTRITION_API_KEY
}

user_exercise = input("Tell me which exercise you did? ")

data = {
    "query":user_exercise,
    "weight_kg":WEIGHT_KG,
    "height_cm":HEIGHT_CM,
    "age":AGE,
    "gender":GENDER
}

response = requests.post(url="https://app.100daysofpython.dev/v1/nutrition/natural/exercise",headers=nutrition_api_header,json=data)
result = response.json()
print(result)

now = datetime.datetime.now()
date = now.strftime("%d/%m/%Y")
time = now.strftime("%H:%M:%S")
exercise = result["exercises"][0]["name"].title()
duration = result["exercises"][0]["duration_min"]
calories = result["exercises"][0]["nf_calories"] 

sheety_add_row_url = os.getenv("sheety_add_row_url")
BEARER_TOKEN = os.getenv("BEARER_TOKEN")


sheety_header = {
    "Authorization":BEARER_TOKEN
}
data = {
    "workout":{
        "date":date,
        "time":time,
        "exercise":exercise,
        "duration":f"{int(duration)} min",
        "calories":calories
    }
}

sheety_response = requests.post(url=sheety_add_row_url,json=data,headers=sheety_header)
print(sheety_response.text)