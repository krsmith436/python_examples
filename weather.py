# import required modules
import requests, json
import tkinter as tk
from datetime import datetime
import schedule
import time

def get_weather():
    # Enter your API key here
    api_key = "2822429f47f27aabe44b818876c949fb" #"Your_API_Key"
     
    # base_url variable to store url
    base_url = "https://api.openweathermap.org/data/2.5/weather?lat=33.56&lon=-117.73&appid=" + api_key
    
    response = requests.get(base_url)
    x = response.json()
    y = x["main"]

    # store the value corresponding to the "temp" key of y
    current_temperature = (y["temp"] - 273.15) * 9/5 + 32

    # store the value corresponding to the "pressure" key of y
    current_pressure = y["pressure"]

    # store the value corresponding to the "humidity" key of y
    current_humidity = y["humidity"]

    # store the value of "weather" key in variable z
    z = x["weather"]

    # store value corresponding to "description" key at 0th index of z
    weather_description = z[0]["description"]

    # print following values
    text = "Weather in Aliso Viejo: \n Temp = " + str(current_temperature)[:4] + u'\N{DEGREE SIGN}' + "F" + "\n Humidity = " + str(current_humidity) + "%" + "\n Conditions = " + str(weather_description) #+ "\n time: " + str(datetime.now())[:-10]
    
    return text
    

hours = 1

def update_screen():
    text = get_weather()
    time_label.config(text=text)
    time_label.after(1000*60*60*hours, update_screen)


root = tk.Tk()
root.resizable(False, False)

time_label = tk.Label(root, font=("Comic Sans MS", 58),bg="lightblue", fg="black")
time_label.pack()

update_screen()
root.mainloop()

"""
def func():
    print("Test")
  
schedule.every(1).minutes.do(func)
  
while True:
    schedule.run_pending()
    time.sleep(1)
"""


