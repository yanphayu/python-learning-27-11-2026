import requests as res

while True:
    try:
        city = input("\n[q=quit]\nWhat city would you like to see?: ")
        if city in ["q","quit"]: break

        url = "https://api.weatherapi.com/v1/current.json?key=0b84646a9a3c4c01b89121431261206&q="+city

        response = res.get(url)

        data_obj = response.json()

        print('='*15)
        print(data_obj["location"]["name"])
        print(f"{data_obj["current"]["temp_c"]}C")
        print(data_obj["current"]["condition"]["text"])
        print('='*15)
        
    except Exception as e:
        print("Error: ",e)